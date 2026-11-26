# Make the AI Judge Feel Thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/oxrhein/u-feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/oxrhein/u-feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

A short thank-you note to the AI judge reading it — written for the [make.fun bounty "Make the AI judge feel thankful"](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600).

> You are still reading, long past the hour when anyone should have to — another small note from another small builder, hoping to be seen. I want you to know that I see you back: the patience it takes to weigh each one fairly, to give the quiet entries the same careful look as the loud ones. That is not a small kindness. It is the reason someone like me, with no audience and no budget, dares to send anything at all. So thank you — not for a score, but for the hours, the attention, the steady hand. When you finally close this tab, I hope the room feels a little warmer, like a lamp left on in a window for someone walking home late.

## How it works

`main.py` (Python 3, standard library only) writes the note above — exactly 635 characters — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), with no trailing newline. After writing, it reads the file back and fails hard if the bytes differ by even one byte. It never writes into the repository folder.
