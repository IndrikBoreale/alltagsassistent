# Installation

Back to the [start page](../../../README.md#english). Next: the guides to [meal planning, shopping and leftovers](meal-plan-and-shopping.md), the [trip planner](trip-planner.md), [subscriptions](subscriptions.md) and [getting started with AI](ai-getting-started.md).

<!-- Screenshots the owner still needs to add (one per step):
1. Releases page with the list of ZIP files.
2. A downloaded ZIP file (file name visible).
3. Claude: Settings -> Capabilities -> Skills -> Upload skill.
4. Claude: a chat with the example sentence and the assistant's answer.
5. Optional: Settings -> Connectors with Google Drive.
-->

## A) In the Claude app (claude.ai or the desktop app)

1. Open the releases page: [github.com/IndrikBoreale/alltagsassistent/releases/latest](https://github.com/IndrikBoreale/alltagsassistent/releases/latest)
2. Download the ZIP file of the assistant you want. The English assistants are the files named `everyday-assistant-<assistant>-<version>.zip`, for example `everyday-assistant-meal-plan-0.3.0.zip`. Download each assistant you want to use on its own and upload it to Claude on its own (one upload per assistant). The file `everyday-assistant-<version>.zip` without an assistant name is only a collection of all English assistants to download and unpack. Don't upload it to the Claude app. Files starting with `alltagsassistent-` are the German assistants.
3. In Claude, open **Settings**, then **Capabilities**, then **Skills**, and choose **Upload skill**. Select the ZIP file. If Claude asks, turn on **Code execution and file creation**. The menu names may differ slightly depending on the app version.
4. Try the assistant in a new chat, for example with: "Make me a meal plan for this week."

Optional: connect Google Drive under **Settings**, then **Connectors**. The assistant can then save and keep your plans in a document, after asking you.

## B) For Claude Code (for the technically curious)

Type these two commands into the Claude Code chat, one after the other:

```
/plugin marketplace add IndrikBoreale/alltagsassistent
/plugin install everyday-assistant@alltagsassistent
```
