# nostr-allowlist

Nostr public keys of people who published something real, reviewed one by one.

**Not on the list means unknown, not bad.** Show an unknown key as "not verified", or put it in a queue, instead of calling it spam.

## Why

Anyone can write on Nostr, so a public website has to decide, without reading everything, what it shows to everyone. Scores built from follows answer that well for people who already have followers. They cannot see someone who just arrived and did good work. This list is for them: it looks at the work, not at the followers.

It covers the authors of specs, themes, articles, code repositories, apps, wikis, sites, music and books.

## Use it

[`pubkeys.txt`](pubkeys.txt) holds one key per line, in hex, the way it stands in an event, and nothing else. This is the file to download.

[`works.txt`](works.txt) is for humans. It holds the same keys in the same order, each with the work that earned it its place and the address of that work. The kind of work is `spec`, `theme`, `article`, `repo`, `app`, `wiki`, `site`, `music` or `book`:

```
<hex key> <kind of work>: <title> <naddr>
```

The list works best next to a follow-based score: show someone who has a good score **or** who is on the list.

A key on the list can still publish a test or an image you do not want. The list says who, not what: keep an eye on your front page.

## What gets a key on the list

The key published at least one work that someone else could read, use or build on. It says nothing about whether the work is good, whether the person is right, or whether there is a person at all: an agent that publishes a real spec gets in. So does a mirror that says what it copies.

A theme counts when it has a real title and a background image that nobody published in a theme before.

These do not count:

- tests, placeholders and empty documents
- ads, and text that has nothing to do with the kind of content it is published as
- attempts to break the sites that display them
- copies of someone else's work that do not say so

Being on the list brings no one else in. Who you follow, like or zap does not matter here.

## What takes a key off the list

Work gets a key on the list, behavior takes it off. People use this list as a filter, so they have to be able to trust it: **good work does not make up for any of this.**

- **Spam:** the same message sent to many people, or ads in other people's threads.
- **Scams:** phishing, fake airdrops, malware.
- **Illegal content:** sexual abuse of minors, threats, other people's private data.
- **Unmarked NSFW:** NSFW content posted without a content warning.
- **Harassment:** going after someone again and again. A single insult is not enough.
- **Compromised key:** someone else got hold of the private key. The owner can come back with a new key.

Something the key signed has to show it. Opinions and swearing do not count.

[`removed.txt`](removed.txt) holds the keys that were taken off, each with the reason (`spam`, `scam`, `nsfw`, `harassment` or `compromised`) and the address of what shows it:

```
<hex key> <reason>: <what happened> <nevent>
```

Illegal content is described but never linked: `<hex key> illegal: <what happened>`.

This file keeps a removed key from being added again by mistake. It is not a blocklist: it only knows keys that were once on the list.

## How it is kept

An AI reads the new works and sorts them. It adds the clear cases, asks a human about the doubtful ones, and never removes a key or brings back a removed one: that is up to the human.

A report against a key on the list is a reason to read it again.

## Add or contest a key

Add one line to `works.txt`, then run this, which checks that the address names the key as its author, puts the line in order and writes `pubkeys.txt`:

```sh
python3 check.py --fix
```

Then open a pull request with both files.

To contest a key, open an issue with the work or the message that is the problem. To take it off, a human moves its line from `works.txt` to `removed.txt`, with the reason, and runs the same command.

## License

[CC0](LICENSE): copy it, change it, build your own list from it, without asking.
