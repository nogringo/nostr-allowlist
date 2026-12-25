# A list of 14,500 Nostr keys that take part in good faith

This summer, someone got their own relay running, set up a NIP-05 address, and asked Nostr what else they could self host. As far as I can tell, nobody follows them. A site that filters by follows would never show their question.

[nostr-allowlist](https://github.com/nogringo/nostr-allowlist) is meant for people like them, and for the sites and apps that would like to hear from them. It is a public list of keys, each one there because of what it posts. You can use it today: it's a text file, under CC0.

## What's in it

Every key comes with one line saying why it is there, and the address of an event it signed that shows it. A few of these lines:

- "newcomer who set up a personal relay and NIP-05, asks what else to self host and why clients want a private key"
- "develops the Quiet Bastion tower defense game and posts release notes for every version"
- "tests Nostr apps and sends developers bug reports and feature ideas"

I asked five large relays who follows these three, and found no one. At least 146 keys on the list are in that situation. A score built from follows has nothing to say about them.

## Behave badly and you're out

A place on the list is never for life. As soon as someone turns to spam, scams, harassment, illegal content or unmarked NSFW, their key comes off, and nothing good they did before makes up for it. Opinions don't count. The key moves to a public file, `removed.txt`, with the reason. (A profile that asks not to be copied or bridged is kept off too, out of respect for the request.)

This is also what gives reports their value. On its own, a report on Nostr is worth nothing today, because anyone can create a hundred keys and report whoever they like. The apps that made reports useful did it by giving value to the keys that sign them, through a web of trust. This list gives value to keys too, based on how they behave instead of who follows them.

When someone on the list reports someone else on the list, both have been read, and the one who reports has something to lose: reporting people to silence them counts against you. Each of these reports is a good reason to read the key again.

## Use it

`pubkeys.txt` has one hex key per line. This is all it takes, in a browser or on a server:

```js
const url = "https://raw.githubusercontent.com/nogringo/nostr-allowlist/main/pubkeys.txt"
const text = await (await fetch(url)).text()
const listed = new Set(text.trim().split("\n"))

const verified = (event) => listed.has(event.pubkey)
```

Read it again from time to time, and keep the last copy in case the download fails.

One rule matters more than the code: **a key that is not on the list is unknown, not bad.** Show it as "not verified", collapse it or put it in a queue, but don't call it spam.

## Already running on it

**[On Air](https://onair.uid.ovh)** lets you go live on Nostr from your browser. Every stream goes through my server, and I don't want it to broadcast illegal content. So only keys on the list can go live: what they post has already been read, and that is probably the best safeguard there is. Anyone can watch. If your key isn't on the list, the page tells you and links to it. ([code](https://github.com/nogringo/onair))

**[Agate](https://agate.uid.ovh)** is a website and a relay built around the list. It adds a second circle, the halo: about 65,000 keys that at least two people on the list follow. They are not on the list themselves, so each app decides what they are worth. On the relay, `wss://agate.uid.ovh`, you can search for people by name, and ask for the reports about a key. Only reports signed by people on the list come back, so a hundred throwaway keys can't bury someone. ([code](https://github.com/nogringo/agate))

My plan is to plug the list into every service I run. **[Open Specs](https://openspecs.uid.ovh)**, a place to publish technical specifications, is next.

## Numbers that mean something

Keys are free on Nostr, so anyone can make a thousand of them. By default, you can't know how many people follow someone, how many likes a post really got, or how many people use a relay. You only know how many keys say so.

Count only the keys on the list, and these numbers start to mean something. For example, about 11,400 listed keys publish a relay list, and about 5,700 of them name `relay.primal.net`. Nobody can move that number by generating keys overnight.

It works for followers, likes, zaps, relays, or anything else you count.

## Other things you could do with it

- **A public front page:** show an event when its author has a good follow-based score or is on the list. The two work well together, since each one sees people the other misses.
- **Replies from strangers:** show the ones from listed keys right away, and collapse the others.
- **Notifications:** let a first message from a listed key ring, and keep the others silent.
- **Hosting:** if you run a Blossom server or a relay, let listed keys upload freely, and be stricter with the others. You are much less likely to end up hosting something illegal.

## What it doesn't do

- **An AI does the reading.** It reads the profile, posts, replies and other public work around a key. The doubtful cases wait for me, and only a human can take a key off. It will get some wrong, which is why every line links to something you can check.
- **It says who, not what.** A listed key can still post something you don't want on your front page.
- **It is slow to let newcomers in.** Spotting them is easy. Knowing whether they belong on the list is hard, because a handful of posts rarely shows how someone behaves. Until there is more to read, their key stays unknown, and it can be read again later.
- **It keeps bridged accounts apart.** About 5,450 accounts copied from Mastodon and other networks are read under the same rules, but they have their own file, `bridged.txt`. Bridges hold their keys, almost always the same one, so you can show their posts without counting them as people on the list.

## Help me find who's missing

If you know someone good who isn't on the list, reply with their npub and I'll have them read. If a line is wrong, about you or someone else, [open an issue](https://github.com/nogringo/nostr-allowlist/issues). And if you plug the list into something, tell me: I'd love to see it.
