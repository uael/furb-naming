# Naming

Names the first session of a folder after its work too, once you turn that on. Furb names each further one by itself.

<img src="window.webp" width="760" alt="The first row calls the session Vouchers in the cart, after its first message.">

It's a kit for [furb](https://github.com/uael/furb). In a session, type:

```
/install naming
```

Then open `/config` and turn on `Name the first session too`. Write what you want done, and with the first answer the session gets a name of two to four words, so you find it again in the list. The agent that answers you picks the name in the same reply, so it costs no extra request.

To give a name of your own, type `/rename` and the name.

## Limits

- Furb names each session after the first one itself since the release that follows 0.5.0. With 0.5.0 this kit names those too.
- A greeting or a test isn't work yet, so the session stays without a name. It gets another chance at your fourth and your twelfth message.
- A message to `main` still reaches the session under its new name, until another one is called `main`.
- An agent that another agent started keeps the name it was given.
