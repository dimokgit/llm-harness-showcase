# One pytest process serves a retry and a replay.
# Inspection excerpt only. Surrounding code and dependencies omitted.

@pytest.mark.anyio
@pytest.mark.parametrize("client", ["2025-11-25", "2026-07-28"], indirect=True)
async def test_cancelled_observer_rejoins_one_child_then_replays(
    client: _Client, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    args = {"targets": ["test_run.py"], "args": ["-s", "-q"], "timeout_seconds": 300, "max_output_chars": 6000}
    (tmp_path / "test_run.py").write_text(
        "from pathlib import Path\n"
        "def test_run():\n"
        "    with Path('runs').open('a') as sink: sink.write('x')\n"
        "    print('kept-output')\n"
        "    assert False\n",
        encoding="utf-8",
    )
    retry = _Client(client.http, client.version)
    await retry.initialize()
    loop = asyncio.get_running_loop()
    started, joined = asyncio.Event(), asyncio.Event()
    release = threading.Event()
    run_process = tools._run_process
    get_or_start = server.SingleFlightGroup.get_or_start

    def observe(*args: Any, **kwargs: Any) -> Any:
        call = get_or_start(*args, **kwargs)
        if not call.is_new:
            joined.set()
        return call

    def hold(*args: Any, **kwargs: Any) -> dict[str, object]:
        loop.call_soon_threadsafe(started.set)
        assert release.wait(timeout=10)
        return run_process(*args, **kwargs)

    monkeypatch.setattr(server.SingleFlightGroup, "get_or_start", observe)
    with patch.object(tools, "_run_process", side_effect=hold) as process:
        original = asyncio.create_task(client.run(args))
        try:
            await asyncio.wait_for(started.wait(), timeout=5)
            original.cancel()
            with pytest.raises(asyncio.CancelledError):
                await original
            replacement = asyncio.create_task(retry.run(args))
            await asyncio.wait_for(joined.wait(), timeout=5)
        finally:
            release.set()
        result = await asyncio.wait_for(replacement, timeout=20)
        replay = await retry.run(args)
    assert process.call_count == 1
    assert process.call_args.kwargs["timeout_seconds"] == 300
    assert result["execution_attempt"] == "joined"
    assert replay["execution_attempt"] == "replayed"
    assert result["exit_code"] == replay["exit_code"] == 1
    assert "kept-output" in result["stdout"] == replay["stdout"]
    assert (tmp_path / "runs").read_text(encoding="utf-8") == "x"
