# Markdown Formatting Cheat Sheet

A quick guide to making GitHub `.md` files clean, readable and easy to navigate.

---

## Headings

Use headings for sections, not for every command. More `#` symbols mean a smaller heading.

```markdown
# Main Title
## Category
### Subcategory
```

## Text Formatting

| Write this | Result |
| --- | --- |
| `**Important**` | **Important** |
| `*Emphasis*` | *Emphasis* |
| `` `pwd` `` | `pwd` |
| `~~Old text~~` | ~~Old text~~ |

**Tip:** Put commands, filenames and HTML tags inside backticks so GitHub displays them literally: `` `<html>` ``.

## New Lines and Spacing

**New paragraph:** Leave a completely blank line between paragraphs.

**New line without a large gap:** Add **two spaces at the end of the preceding line**, then press Enter.

Example (the spaces after the first line matter):

```markdown
*`pwd`*  
**What it does:** Shows your current directory.  
**Example:** `pwd`

*`ls`*  
**What it does:** Lists files.
```

Alternatively, use `<br>` for an explicit line break, but two trailing spaces keep your Markdown simpler.

## Lists

```markdown
- First item
- Second item
  - Nested item

1. First step
2. Second step
```

Use lists for actual lists. For command descriptions, plain lines often look less cluttered.

## Code Blocks

Use three backticks before and after multiline code. Add a language name for syntax highlighting.

````markdown
```bash
pwd
ls -la
```

```python
print("Hello")
```

```html
<h1>Welcome</h1>
```
````

**Important:** Always put terminal output inside a code block. Otherwise, characters such as `#`, `*`, `-`, `|` and `<html>` can be interpreted as formatting.

## Links, Dividers and Quotes

```markdown
[TryHackMe](https://tryhackme.com/)

---

> A useful note or warning.
```

- `[Label](URL)` makes a clickable link.
- `---` on its own line makes a horizontal divider.
- `>` creates a block quote.

## Tables

```markdown
| Command | Purpose |
| --- | --- |
| `pwd` | Current directory |
| `ls` | List files |
```

Tables work well for short comparisons, but are harder to read when descriptions are long.

---

## My Recommended GitHub Notes Layout

Copy this structure for your TryHackMe notes:

````markdown
# Day 4 - Linux Basics

**Difficulty:** Easy  
**Topic:** Linux

---

## Summary

A short explanation of the room.

## Commands

*`pwd`*  
**What it does:** Shows your current directory.  
**When to use it:** To check your location.  
**Example:** `pwd`

*`ls -l`*  
**What it does:** Lists files with details.  
**When to use it:** To check permissions and ownership.  
**Example:** `ls -l`

---

## Terminal Output

```console
$ pwd
/home/user
```

---

## Lessons Learned

Summarise the key points here.
````

## Quick Rules to Remember

1. Use `#` for the document title and `##` for major sections.
2. Put a blank line before and after headings, lists and code blocks.
3. Use two trailing spaces for a new line within one entry.
4. Use backticks around commands and HTML tags.
5. Use fenced code blocks for scripts and terminal output.
6. Use `---` sparingly to separate major sections.
7. Check GitHub's **Preview** tab before committing.
