---
date: December 2026
image: images/thumbs/blog-flopshop.png
---
# Proper infrastructure for RTL interviews
Software interviews are easy to set up. Big companies pay for CoderPad, and free tools like sharepad.io (a favorite of mine) let you open a pad and send a link in seconds.

RTL interviews don't have that. When my 2 p.m. RTL interview comes up, I want a collaborative SystemVerilog environment open immediately, and I want my candidate to do nothing but click a link and join my session.

EDA Playground comes close, and it has taught a lot of engineers (myself included), but the interviewer has to log in. What I want is the sharepad.io of SystemVerilog.

So I built **[flopshop.io](https://flopshop.io)** which is now available, completely free (forever).

![An interviewer and a candidate editing the same design in a live session, then running it and viewing the waveform](images/flopshop/live-run.mp4 "An interviewer and a candidate in one Live Link session: the candidate fixes the counter, and one click on Run shows the waveform.")

- **Live Link:** you and your candidate edit the same code in real time.
- **Simulate in the browser:** lint with slang, run, and view waveforms.
- **Save the result:** a Short Link (stored on the server) or a Full Link (the code lives in the URL itself).

**To use it in an interview:** open flopshop.io, click Share → Live Link, and send it to your candidate. When you're done, save a Short or Full Link to keep the code.

You can also use this as a general SV playground if you're learning (or teaching)!

It's early, so feedback is very welcome at fredtombs[at]gmail[dot]com.
