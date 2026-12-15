# Day 7 Home (Page) Alone

**Link:** https://tryhackme.com/room/webbasics-aoc2026-hap1rzb4an  
**Difficulty:** Easy | **Date:** 2026-12-12/13 | **Tags:** web, privesc
**Cheat sheet:** [HTML, CSS and JavaScript](../cheatsheets/HTML-CSS-JavaScript.md)


## Summary

Learn how the web works and meet new AoC characters along the way.

Home alone in an empty Wareville, McSkidy isn't ready to panic. Last week on Day 6, she used an LLM to investigate the email that sent Wareville away on holiday. Today, it's time to focus on the suspicious URL buried inside it. By taking it apart and learning how the website really works, we will uncover who was behind the phishing email and learn many things along the way.



## Learning Objectives

- Learn the building blocks of a web page: HTML, CSS, and JS.
- Explore how the World Wide Web works behind the scenes.
- Investigate the URL and get closer to uncovering the AoC mystery.



## Notes

### Investigating the suspicious link

**URL:** `https://tbfc-holiday-2026.thm/confirm`

The base site looks like a normal HR portal. It requests:

- Full Name
- Department / Team
- Systems and applications used daily
- Current system password
- Security tools used by the team

### HTML source of the site

```html
<!DOCTYPE html>
<html>

<head>
  <title>TBFC Holiday Gift Portal</title>
  <style>
    body { background: #fdf6e3; font-family: Arial; }
    h1 { color: #1a4731; }
    button { background: #c9a84c; color: #1a4731; }
  </style>
</head>

<body>
  <h1>🎄 TBFC Holiday Gift Portal</h1>
  <p>Please confirm your details below.</p>

  <form method="POST" action="/submit">
    <label>Full Name</label>
    <input type="text" value="Sarah" />

    <label>Department / Team</label>
    <input type="text" />

    <label>Which systems and applications do you use daily?</label>
    <textarea rows="2"></textarea>

    <label>For account verification, please enter your current system password</label>
    <input type="password" />

    <label>What security tools does your team use?</label>
    <textarea rows="2"></textarea>
    <small>Our IT team uses this to ensure your systems stay correctly configured during your time off.</small>

    <button type="submit">Claim My Gift →</button>
  </form>
</body>

</html>
```

### Important lines in the source

**Line 1: `<!DOCTYPE html>`**  
Tells the browser to use modern HTML standards. Without it, browsers may enter a compatibility rendering mode.

**Lines 6–10: `<style>` block**  
CSS controls colours, fonts and layout. This helps the page look like a professional HR portal.

**Line 17: `method="POST"`**  
The form submits data to the server using POST. GET is typically used to retrieve resources, though GET requests can also carry parameters.

**Lines 28–29: `type="password"`**  
A legitimate HR gift form should not ask for your system password. This is a major phishing warning sign.

**Line 35: `type="submit"`**  
Clicking **Claim My Gift** submits the form, sending its submitted fields to the server.



## Lessons Learned

### HTML

HTML provides the structure of a web page.

**`<html>...</html>`**  
Wraps the HTML document.

**`<head>...</head>`**  
Contains metadata, page title and links or embedded styles and scripts.

**`<body>...</body>`**  
Contains visible content such as headings and paragraphs.

**Simple HTML page:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <title>AoC Website</title>
</head>
<body>
  <img src="https://tryhackme.com/img/favicon.png" width="100px">
  <h2>Welcome to Wareville!</h2>
  <p>
    This town is home to the places that keep the Christmas running:
    the town hall, harbour, power grid, TBFC office, and more.
    Don't forget to visit The Rusty Packet, our local pub!
  </p>
</body>
</html>
```

### CSS (Cascading Style Sheets)

CSS defines the appearance of HTML elements, including colours, fonts, sizes, alignment and backgrounds. CSS uses selectors and rules rather than HTML tags.

**Example rule:** `h1 { color: red; }`  
Makes all `h1` headings red.

**Same page, with CSS added:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <title>AoC Website</title>
  <style>
    body { /* #f0f4f8 is light-blue in hex */
      background-color: #f0f4f8;
      text-align: center;
      font-family: "Comic Sans MS", cursive;
      max-width: 600px;
      margin: 40px auto;
    }
    h2 {
      color: red;
    }
  </style>
</head>
<body>
  <img src="https://tryhackme.com/img/favicon.png" width="100px">
  <h2>Welcome to Wareville!</h2>
  <p>
    This town is home to the places that keep the Christmas running:
    the town hall, harbour, power grid, TBFC office, and more.
    Don't forget to visit The Rusty Packet, our local pub!
  </p>
</body>
</html>
```

### JavaScript

JavaScript adds behaviour and interactivity to websites, such as animations, pop-ups, notifications and dynamic updates. A simple phishing form can work without JavaScript, while more complex web applications often rely on it heavily.

### DNS

DNS translates domain names such as `tbfc-holiday-2026.thm` into IP addresses such as `10.10.87.42`. The browser uses the resolved address to connect to the server. DNS lookups are commonly needed when visiting websites, although cached results may be reused.

### HTTP

HTTP (Hypertext Transfer Protocol) defines how clients and servers exchange requests and responses. HTTPS uses HTTP over an encrypted connection.

**Typical process:**

1. Open `https://tbfc-holiday-2026.thm/confirm`.
2. The browser resolves `tbfc-holiday-2026.thm` to `10.10.87.42` (example from the room).
3. The browser connects to that address, typically over HTTPS.
4. It requests the `/confirm` resource using HTTP.
5. The server responds with content and headers; the browser may make further requests for CSS, JavaScript and images.

**Common HTTP methods**

**`GET`**  
Retrieves a resource, such as opening a web page.

**`POST`**  
Submits data, such as a form or comment.

**`DELETE`**  
Requests deletion of a resource, when supported and authorised.

**Headers and status codes**

**`User-Agent`**  
Identifies the client software and often its operating system.

**`200 OK`**  
The request succeeded.

**`404 Not Found`**  
The server could not find the requested resource.

### DNS lookup process

1. **Browser → DNS resolver:** What is the IP address of `tbfc-holiday-2026.thm`?
2. **DNS resolver → Browser:** Returns `10.10.87.42`.
3. **Browser → Web server:** Connects to the resolved address and requests the page using the domain name.

### Example HTTP request

```http
GET /confirm HTTP/1.1
Host: tbfc-holiday-2026.thm
User-Agent: Mozilla/5.0
Accept: text/html
```

**`GET /confirm HTTP/1.1`**  
Requests the `/confirm` page.

**`Host`**  
Specifies the requested domain.

**`User-Agent`**  
Identifies the browser/client.

**`Accept`**  
Indicates content types the browser accepts.

### Example HTTP response

```http
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 1842
Set-Cookie: session=abc123; HttpOnly

<!DOCTYPE html>
<html>
<head><title>TBFC Holiday...</title></head>
```

**`HTTP/1.1 200 OK`**  
Indicates success.

**`Content-Type: text/html`**  
Identifies the response body as HTML.

**`Content-Length: 1842`**  
Indicates the response body length in bytes.

**`Set-Cookie: session=abc123; HttpOnly`**  
Asks the browser to store a cookie. `HttpOnly` prevents client-side JavaScript from reading that cookie.

**`<!DOCTYPE html>`**  
Marks the beginning of an HTML document in the response body.

*Note: The original notes ended partway through the HTTP response example. The example above is closed for readability, not presented as a complete captured response.*

## Linked Sources
Cheatsheets - [HTML, CSS, JavaScript Key Commands](../cheatsheets/HTML-CSS-JavaScript.md)
