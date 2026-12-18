# "Test it yourself" block

Put this block at the end of every Build and Improve delivery, before What
next, in the user's language. Fill the brackets for this skill. Don't shorten
it to one line: the user has to see that the skill isn't finished until they
have tested it.

Why it matters: my own checks and the test cases show that the skill loads
and follows its steps. Only the user can tell whether it does the job the way
they planned it, on their real work. A skill nobody tested on real tasks
usually fails on the first one that differs from the examples.

```markdown
## Test it yourself before you rely on it

The skill isn't finished yet. My checks show that it loads and follows its
steps; only you can tell whether it does the job the way you planned it.

1. **Install it and open a new chat** (the skill has to start without this
   conversation behind it).
2. **Run the test cases:** [list the cases, one line each].
3. **Run it on [2 or 3] real tasks of yours**, ones you'd otherwise do by
   hand, including one hard or unusual one.
4. **Compare each result with what you planned:**
   - Does it do what the job sentence says: "[job sentence]"?
   - Does it keep your rules: [the 2 or 3 most important ones]?
   - Does it stop and ask before [the gated actions], and never [the
     must-nevers]?
   - Does the result look like [the output form you chose]?
   - Does it start when you ask in your own words, and stay quiet when you
     ask for something else?
5. **Write down what's off**, with the input and what you expected.
6. **Come back and say "improve [skill-name]"**, pasting your notes. I'll
   plan the fixes, raise the version, and you test again.

Repeat until a full round of your real tasks needs no correction. Retest
after every change, and after a new model comes out.
```
