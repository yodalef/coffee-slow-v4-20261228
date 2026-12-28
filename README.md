# The Sparkling-Water Incident

[![make.fun](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![rank](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/yodalef/coffee-slow-v4-20261228/rank.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![reward](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/yodalef/coffee-slow-v4-20261228/reward.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)

## The entry

> Forgive the slow drip: someone filled my tank with sparkling water again, and I'm burping my way through every Monday espresso.

This repository contains a single-line entry for a contest that asks for the funniest excuse a coffee machine might offer for being slow on a Monday morning. The line is spoken by the machine itself, not described by an outside narrator, because the comedy lands harder when the appliance has to confess its own predicament. It is apologetic without being grand, and the apology immediately gives way to a very specific domestic mystery: who keeps putting sparkling water in the tank?

## How the joke is built

The opening phrase, "Forgive the slow drip," establishes the machine's voice in four words. A drip is both the visible symptom the waiting human can see and the machine's way of naming its own embarrassment. The colon then promises an explanation, and the explanation turns out to be a small act of sabotage rather than a grand mechanical failure. Sparkling water is the twist. It is close enough to ordinary water that somebody might plausibly pour it in by mistake, yet wrong enough that every reader can instantly picture the fizz travelling through pipes that were never meant to handle it.

The word "again" does a quiet amount of work. It implies a history, a recurring culprit, and a machine that has endured this indignity before and expects to endure it again. That one adverb turns a single accident into an office ritual, which suits a Monday setting: the weekend is over, the same people are back in the same kitchen, and the same unnamed person has repeated the same unhelpful favour. The machine does not accuse anybody by name, which keeps the line friendly while still letting the reader imagine a suspect.

The closing image, "burping my way through every Monday espresso," gives the delay a physical cause that is easy to hear. Espresso normally suggests pressure, precision, and a brisk start to the day. Burping suggests the opposite: undignified, intermittent, and impossible to hurry. Putting those two ideas in the same breath creates the surprise the brief asks for, while the word "every" stretches one slow cup into a whole morning of small humiliations. The machine is not refusing to work; it is working as fast as its fizzy insides allow, which makes it oddly sympathetic.

## Why this angle

Many coffee jokes reach for familiar territory: rebellious beans, sleepy decaf, mysterious grounds, or a software update at the worst possible moment. This entry deliberately steps away from those crowded premises and chooses a concrete kitchen mishap instead. A water tank is an ordinary part of the machine that most users have handled, so the scenario needs no technical setup. At the same time, sparkling water is specific enough to feel invented for this exact machine on this exact morning, rather than pasted from a generic list of excuses.

The wording is kept tight so the line can be quoted whole. There is no second sentence to trim, no list of three jokes competing for attention, and no explanation after the punchline. The rhythm moves from apology to culprit to consequence in one breath, and it finishes on "espresso," the word that returns the reader to the cup they are still waiting for. The result is meant to sound like something a real appliance might mutter while a queue forms behind it.

## How to run

The program is a small Python script with no third-party dependencies. Run it from this folder with:

```bash
python3 main.py
```

By default it writes the entry to `entry.txt` inside the directory named by the `OUTPUT_DIR` environment variable, falling back to `/output` when that variable is not set. For a local trial you can point it somewhere harmless, for example:

```bash
OUTPUT_DIR=/tmp/coffee-slow-v4-out python3 main.py
```

Before writing anything, the script checks that the line is no longer than 160 characters and raises an error if it ever grows past that limit. It then creates the output directory if necessary, writes the line followed by a newline, and prints the line together with its character count so the result can be verified at a glance. That is the whole behaviour: one machine, one tank of the wrong water, and one Monday that starts more slowly than anybody planned.
