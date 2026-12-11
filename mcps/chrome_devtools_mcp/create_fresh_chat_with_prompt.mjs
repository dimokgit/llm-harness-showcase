// Showcase excerpt from the original package; surrounding code omitted.

async function waitForCanonicalFreshTargetUrl(connection, targetId, projectRootUrl) {
  const deadline = Date.now() + TARGET_READY_TIMEOUT_MS;
  while (Date.now() < deadline) {
    let canonicalUrl;
    try {
      canonicalUrl = await canonicalBlankChatTargetUrl(connection, targetId);
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      throw freshAmbiguous(message);
    }
    if (canonicalUrl) {
      if (!isSameProjectConversationUrl(projectRootUrl, canonicalUrl)) {
        throw freshAmbiguous(
          `submitted target settled outside the source Project: ${canonicalUrl}`,
        );
      }
      return canonicalUrl;
    }
    await delay(POLL_MS);
  }
  throw freshAmbiguous(
    'submitted target did not settle to a canonical conversation in the source Project.',
  );
}

export async function createFreshChatWithConnection(
  connection,
  request,
  submitPrompt = submitChatPromptWithConnection,
) {
  requireRequest(request);
  const projectRootUrl = projectRootFromSourceChatUrl(request.source_chat_url);
  let targetId = null;

  try {
    const created = await connection.send('Target.createTarget', {
      url: projectRootUrl,
      background: false,
    });
    if (!created || typeof created.targetId !== 'string' || !created.targetId) {
      throw freshAmbiguous('Chrome did not return the created target identity.');
    }
    targetId = created.targetId;

    const resolved = await waitForFreshProjectTargetReady(
      connection,
      targetId,
      projectRootUrl,
    );

    let submitted;
    try {
      submitted = await submitPrompt(
        connection,
        {
          exact_tab_url: projectRootUrl,
          text: request.text,
        },
        resolved,
      );
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      if (message.startsWith('ChatGPT submission outcome is ambiguous')) {
        throw freshAmbiguous(message);
      }
      throw error;
    }

    if (submitted?.submitted !== true) {
      throw freshAmbiguous('submission helper returned an invalid success result.');
    }
    const destinationUrl = await waitForCanonicalFreshTargetUrl(
      connection,
      targetId,
      projectRootUrl,
    );

    return {
      destination_url: destinationUrl,
      submitted: true,
    };
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    if (message.startsWith(AMBIGUOUS_PREFIX)) {
      throw error;
    }

    if (!targetId) {
      throw freshAmbiguous(
        `target creation was attempted but no rollback-safe target identity is available. ${message}`,
      );
    }

    try {
      await rollbackCreatedTarget(connection, targetId);
    } catch (rollbackError) {
      const rollbackMessage =
        rollbackError instanceof Error ? rollbackError.message : String(rollbackError);
      throw freshAmbiguous(
        `pre-dispatch failure could not be rolled back. failure=${message}; rollback=${rollbackMessage}`,
      );
    }
    throw error;
  }
}
