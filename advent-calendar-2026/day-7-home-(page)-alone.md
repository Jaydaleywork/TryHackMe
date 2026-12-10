# Day 7 Home (Page) Alone
**Link:** https://tryhackme.com/room/webbasics-aoc2026-hap1rzb4an
**Difficulty:** Easy | **Date:** 2026-12-12/13 | **Tags:** web, privesc

## Summary
Learn how the web works and meet new AoC characters along the way.

Home alone in an empty Wareville, McSkidy isn't ready to panic. Last week on Day 6, she used an LLM to investigate the email that sent Wareville away on holiday. Today, it's time to focus on the suspicious URL buried inside it. By taking it apart and learning how the website really works, we will uncover who was behind the phishing email and learn many things along the way.

## Learning Objectives
Learn the building blocks of a web page: HTML, CSS, and JS
Explore how the World Wide Web works behind the scenes
Investigate the URL and get closer to uncovering the AoC mystery

## Notes
Investigating suspicious link  https://tbfc-holiday-2026.thm/confirm

Base site looks like a nice normal HR site, requesting Full Name, Department / Team, what systems and apps are used daily, current system password, and security tools used by team

Code behind the site:

<!DOCTYPE html>
<html>
 
  <head>
    <title>TBFC Holiday Gift Portal</title>
    <style>
      body   { background: #fdf6e3; font-family: Arial; }
      h1     { color: #1a4731; }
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


Line 1
<!DOCTYPE html>
Tells the browser: this is a web page. Without it, browsers guess and often guess wrong.

Lines 6–10
<style> block
CSS: controls colours, fonts, and layout. This is what makes the page look like a professional HR portal.

Line 17
method="POST"
POST sends data to the server when the form is submitted. GET only fetches a page.

Lines 28–29
type="password"
A real HR form never asks for your system password. This is the field that should have stopped everyone.

Line 35
type="submit"
Clicking "Claim My Gift" triggers the POST request, sending everything in the form to the server.




## Lessons Learned
## HTML
Tags:
<html> </html> - The whole HTML page should be wrapped in the <html> tag
<head> </head> - for styles and JavaScript
<body> </body> Content actually seen on the web page, like paragraphs

Simple HTML web page example:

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


## CSS (Cascading Style Sheets)
- Defines the style of HTML elements: colors, fonts, sizes, alignment, and backgrounds. 
- Without CSS, every website would look the same - and pretty boring. 
- CSS syntax is different from HTML: instead of tags, you write rules

Tags:
h1 { color: red; } makes all headings red


Same page, but with CSS:
           <!DOCTYPE html>
<html lang="en">
<head>
  <title>AoC Website</title>
<style>
  body {    /* #f0f4f8 is light-blue in hex */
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

## JavaScript
JavaScript is at the core of modern websites. Without it, sites are static: no animations, no pop-ups, no sounds and notifications, no interactivity. A simple phishing page like the one you just saw doesn't need JavaScript, but complex apps like TryHackMe can't function without it. JavaScript is a big topic, so let's skip the details for now.

## DNS
In short, DNS is a protocol that translates human-readable labels like tbfc-holiday-2026.thm (domain names) into numbers like 10.10.87.42 (IP addresses). Machines only understand IP addresses, so DNS resolution is very important - it happens every time you open any website.

## HTTP
Process:
Once your browser locates the website's IP address, it connects to it. Both your browser and billions of websites worldwide follow the rules of HTTP (Hypertext Transfer Protocol). By these rules, your browser starts with a request, such as "give me the /confirm page". The website then finds the page on its server and creates a response: the HTML, CSS, and JavaScript for that page. In summary, the whole process looks like this:

You open the URL, such as https://tbfc-holiday-2026.thm/confirm
Your browser resolves tbfc-holiday-2026.thm to 10.10.87.42 IP
Your browser connects to the resolved IP address
Your browser gets the page from the URL: /confirm
Your browser requests the page via the HTTP protocol
The website responds to you with the web page conten


GET: Used when you simply open the page in a web browser
POST: Used when you log in, send a form, add a comment, etc.
DELETE: Used when you want to delete a comment, user, etc.
And many other methods

User-Agent header describes your browser and OS. In response, the server sends data, its own headers, and a status code.
200 means OK
404 means Not Found

## DNS Lookup process
DNS Lookup
Before any page loads, your browser has to turn the name into an address.

Your browser -> Asks: "what is the address for..." tbfc-holiday-2026.thm -> DNS resolver

DNS resolver -> Replies with the server's IP address -> 10.10.87.42 -> Your browser

Your browser -> Connects to that IP and requests the page -> https://10.10.87.42 -> Web server

Request - Browser -> server

GET /confirm HTTP/1.1 - A request to GET the confirm page
Host: tbfc-holiday-2026.thm - Domain you requested to access
User-Agent: Mozilla/5.0 - The identifier of your web browser
Accept: text/html - Formats your browser accepts
Response - server → browser
HTTP/1.1 200 OK - Server's status code (200 OK)
Content-Type: text/html - The body is an HTML page
Content-Length: 1842 - Size of the HTML page in bytes
Set-Cookie: session=abc123; HttpOnly - Server stores a record in your browser
<!DOCTYPE html> - Start of the HTML page (Tab 2)
<html>
<head><title>TBFC Holiday...
