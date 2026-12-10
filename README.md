# Your Session Has Expired: The One-Line Version That Hurts

Entry for the make.fun bounty
[u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

## The line

> Your session expired. Your unsaved work went with it. Log in again — the 'remember me' box was lying.

101 characters, one line, no trailing newline.

## How it works

`main.py` writes exactly that line to `/output/entry.txt`. Nothing else.
It asserts the line is a single line of at most 199 characters before
writing, and leaves the output readable by every user (mode 0644).

## Run

```sh
python3 main.py
cat /output/entry.txt
```
