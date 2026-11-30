# Using the workflow with other AI assistants

The two files in this folder let ChatGPT, Gemini, Microsoft Copilot or any assistant that accepts instructions and file uploads run the same review workflow.

- `SYSTEM_PROMPT.md`: short instructions (about 2,300 characters) to paste as the assistant's instructions.
- `MANUSCRIPT_REVIEW_KNOWLEDGE.md`: the full workflow, all ten modules in one file, to upload as a knowledge file.

Download both from GitHub (open the file, then "Download raw file").

## ChatGPT

Create a Project (or a custom GPT), paste `SYSTEM_PROMPT.md` into its instructions and upload `MANUSCRIPT_REVIEW_KNOWLEDGE.md` as a project file (or GPT knowledge). Start chats inside the Project and write "review this manuscript" with the manuscript attached.

## Gemini

Create a Gem, paste `SYSTEM_PROMPT.md` into its instructions and add `MANUSCRIPT_REVIEW_KNOWLEDGE.md` as a knowledge file.

## Microsoft Copilot

Create an agent (or a notebook, if available to you), paste `SYSTEM_PROMPT.md` into its instructions and add `MANUSCRIPT_REVIEW_KNOWLEDGE.md` as knowledge.

## Any other assistant

In a new chat, attach `MANUSCRIPT_REVIEW_KNOWLEDGE.md` and the manuscript, paste the text of `SYSTEM_PROMPT.md`, and add "review this manuscript". This works for one conversation; repeat in each new chat.

## Differences from the Claude version

The review content is the same. What depends on the assistant:

- Word files and real tracked changes need an assistant that can create and edit files. Otherwise the outputs come in the chat, and approved edits as "current text / replacement text".
- Reference and trial checks need web access. Otherwise they are listed as unverified.
- Some assistants follow very long knowledge files less reliably than Claude follows installed skills. If a stage is skipped, ask for it by name ("now run the unrealized-claims audit").

Check your institution's rules before uploading unpublished manuscripts to any AI service.
