# nostr-allowlist

Nostr public keys that take part in good faith, reviewed one by one.

**Not on the list means unknown, not bad.** Show an unknown key as "not verified", or put it in a queue, instead of calling it spam.

## Why

Anyone can write on Nostr, so a public website has to decide, without reading everything, what it shows to everyone. Scores built from follows answer that well for people who already have followers. They cannot see someone who just arrived and behaves well. This list is for them: it looks at what a key does, not at who follows it.

Nobody has to publish anything special to get in. A spec, a theme or a repository is often how a key gets noticed, but it is not an entry ticket.

## Use it

[`pubkeys.txt`](pubkeys.txt) holds one key per line, in hex, the way it stands in an event, and nothing else. This is the file to download.

To check an npub, paste it in the search box of [Agate](https://agate.uid.ovh): these files only hold hex keys.

[`reviews.txt`](reviews.txt) is for humans. It holds the same keys in the same order, each with the reason it is there and the address of an event it signed that shows it:

```
<hex key> reviewed: <why> <nevent or naddr>
```

The other lines date from when a single work was enough to get in. They start with the kind of work: `spec`, `theme`, `article`, `repo`, `app`, `wiki`, `site`, `music` or `book`.

```
<hex key> <kind of work>: <title> <naddr>
```

These keys stay on the list. Each line becomes a `reviewed` line once there is enough to read around its key to judge it under the rules below.

[`bridged.txt`](bridged.txt) holds accounts from other networks, mostly Mastodon, that a bridge copies to Nostr. They are read under the same rules, and written the same way as in `reviews.txt`, but **they are not on the list**: the bridge holds their keys, not the people, and most of them never chose to be on Nostr. Nearly all of these keys belong to one bridge, [Mostr](https://mostr.pub). If your app shows bridged posts, add this file to the list: the key is the first 64 characters of each line. Leave it out when you count people, or when a key gives a right.

The list works best next to a follow-based score: show someone who has a good score **or** who is on the list.

A key on the list can still publish a test or an image you do not want. The list says who, not what: keep an eye on your front page.

## Used by

- **[On Air](https://onair.uid.ovh)**, live streaming: only keys on the list can go live. Anyone can watch.
- **[Agate](https://agate.uid.ovh)**, a website and a relay built around the list: search for people, and read only the reports signed by people on it.
- **[Open Specs](https://openspecs.uid.ovh)**, a place to publish technical specifications: the home page, the feeds and search engines only get what people on the list wrote. Everything else can still be read and searched, marked "not verified".
- **[iolite](https://github.com/nogringo/iolite)**, private messages: message requests from people on the list come first, and say so.
- **[nostr-mail-server](https://github.com/nogringo/nostr-mail-server)**, email for Nostr keys: an admin can let everyone on the list send mail without an invitation.

So far, all of these are my own projects. If you use the list somewhere else, open an issue and I will add yours here.

## What gets a key on the list

A review reads everything public around a key: its profile, its notes and replies, its articles, themes, code and other works, the reports it sent and the reports it received. The key gets in when all of this shows someone who takes part in good faith.

- **A work helps, but is not required.** Good conversations are enough.
- **Reports are read, not counted.** Anyone can send a hundred of them. What matters is what the reported key really signed. The reports a key sent count too: pointing out scams speaks for it, reporting people to silence them speaks against it.
- **Conduct counts, opinions and popularity do not.** Who you follow, like or zap does not matter here.
- **Too little to read means unknown.** The key is not refused, it can be read again later.

Being on the list does not say that the person is right, or that there is a person at all: an agent, or a mirror that says what it copies, is read like anyone else. It brings no one else in either.

What decides between `reviews.txt` and `bridged.txt` is who holds the key. Someone who copies their own Mastodon posts to Nostr with their own key is on the list.

These do not count as works:

- tests, placeholders and empty documents
- themes without a real title, or whose background image was already published in someone else's theme
- ads, and text that has nothing to do with the kind of content it is published as
- attempts to break the sites that display them
- copies of someone else's work that do not say so

## What takes a key off the list

People use this list as a filter, so they have to be able to trust it. Any of this takes a key off the list, or keeps it from getting on: **nothing good the key did makes up for it.**

- **Spam:** the same message sent to many people, or ads in other people's threads.
- **Scams:** phishing, fake airdrops, malware.
- **Illegal content:** sexual abuse of minors, threats, other people's private data.
- **Unmarked NSFW:** NSFW content posted without a content warning.
- **Harassment:** going after someone again and again. A single insult is not enough.
- **Compromised key:** someone else got hold of the private key. The owner can come back with a new key.
- **Opt-out:** the profile asks not to be copied, reused or bridged. This is a wish to respect, not a fault.

Something the key signed has to show it. Opinions and swearing do not count.

A key whose owner asked every relay to erase it (NIP-62), and only deleted things or changed settings since, is taken off.

[`removed.txt`](removed.txt) holds the keys that were taken off, each with the reason (`spam`, `scam`, `nsfw`, `harassment`, `compromised` or `opt-out`) and the address of what shows it:

```
<hex key> <reason>: <what happened> <nevent>
```

Illegal content is described but never linked: `<hex key> illegal: <what happened>`.

This file keeps a removed key from being added again by mistake. It is not a blocklist: it only knows keys that were once on the list or in `bridged.txt`.

## How it is kept

An AI reads the keys it comes across, often through a new work. It adds the clear cases, asks a human about the doubtful ones, and never removes a key or brings back a removed one: that is up to the human.

A report against a key on the list is a reason to read it again.

## Add or contest a key

To have a key read, yours or someone else's, open an issue with its npub. Nothing else is needed. If there is too little to read yet, the key stays unknown and can be read again later.

To add a key yourself, read it as described above, add one `reviewed` line to `reviews.txt`, then run this, which checks that the address names the key as its author, puts the line in order and writes `pubkeys.txt`:

```sh
python3 check.py --fix
```

Then open a pull request with both files. A bridged account goes in `bridged.txt` instead, with the same kind of line.

To contest a key, open an issue with the event that is the problem. To take it off, a human moves its line from `reviews.txt` or `bridged.txt` to `removed.txt`, with the reason, and runs the same command.

## License

[CC0](LICENSE): copy it, change it, build your own list from it, without asking.
