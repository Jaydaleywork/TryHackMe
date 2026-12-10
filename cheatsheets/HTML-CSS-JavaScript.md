# HTML

HTML (HyperText Markup Language)

HTML creates the structure and content of a webpage. It defines headings, paragraphs, images, links, buttons, forms and other elements.

---

## Document Structure

*`<!DOCTYPE html>`*
- **What it does:** Tells the browser the document uses modern HTML.
- **When to use it:** At the very beginning of every HTML document.
- **Example:** `<!DOCTYPE html>`

*`<html>`*
- **What it does:** Contains the entire HTML document.
- **When to use it:** Wraps everything except the DOCTYPE declaration.
- **Example:** `<html lang="en">...</html>`

*`<head>`*
- **What it does:** Contains information about the webpage that isn't normally displayed.
- **When to use it:** When defining the page title, metadata, stylesheets or scripts.
- **Example:** `<head><title>My Website</title></head>`

*`<body>`*
- **What it does:** Contains the visible content of a webpage.
- **When to use it:** When adding headings, text, images, buttons and other visible elements.
- **Example:** `<body><h1>Hello World</h1></body>`

*`<meta>`*
- **What it does:** Provides information about the webpage.
- **When to use it:** When setting character encoding or configuring responsive layouts.
- **Example:** `<meta charset="UTF-8">`

*`<title>`*
- **What it does:** Sets the webpage's browser-tab title.
- **When to use it:** When naming a webpage.
- **Example:** `<title>My Website</title>`

---

## Text and Headings

*`<h1> to <h6>`*
- **What it does:** Creates headings of different levels.
- **When to use it:** When organising webpage content into sections.
- **Example:** `<h1>Main Heading</h1>`

*`<p>`*
- **What it does:** Creates a paragraph.
- **When to use it:** When displaying normal text.
- **Example:** `<p>Welcome to my website.</p>`

*`<br>`*
- **What it does:** Inserts a line break.
- **When to use it:** When text needs to continue on a new line without creating another paragraph.
- **Example:** `Hello<br>World`

*`<strong>`*
- **What it does:** Marks text as important, normally displayed in bold.
- **When to use it:** When highlighting warnings or important information.
- **Example:** `<strong>Important!</strong>`

*`<em>`*
- **What it does:** Emphasises text, normally displayed in italics.
- **When to use it:** When stressing a particular word or phrase.
- **Example:** `<em>Please read carefully.</em>`

---

## Links and Images

*`<a>`*
- **What it does:** Creates a hyperlink.
- **When to use it:** When linking to another webpage or website.
- **Example:** `<a href="https://example.com">Visit Website</a>`

*`<img>`*
- **What it does:** Displays an image.
- **When to use it:** When adding photographs, logos or graphics.
- **Example:** `<img src="photo.jpg" alt="A photograph">`

---

## Lists

*`<ul>`*
- **What it does:** Creates a bulleted list.
- **When to use it:** When listing items without a specific order.
- **Example:** `<ul><li>Apple</li><li>Orange</li></ul>`

*`<ol>`*
- **What it does:** Creates a numbered list.
- **When to use it:** When displaying instructions or steps in order.
- **Example:** `<ol><li>Step One</li><li>Step Two</li></ol>`

*`<li>`*
- **What it does:** Defines an individual list item.
- **When to use it:** Inside ordered or unordered lists.
- **Example:** `<li>Apple</li>`

---

## Page Layout

*`<div>`*
- **What it does:** Groups HTML elements together.
- **When to use it:** When creating containers for styling or layout.
- **Example:** `<div class="container">Content</div>`

*`<span>`*
- **What it does:** Groups small sections of inline content.
- **When to use it:** When styling individual words within a paragraph.
- **Example:** `<span class="highlight">Important</span>`

*`<header>`*
- **What it does:** Defines introductory content for a page or section.
- **When to use it:** When creating a website header.
- **Example:** `<header><h1>My Website</h1></header>`

*`<nav>`*
- **What it does:** Defines a navigation area.
- **When to use it:** When creating website menus.
- **Example:** `<nav><a href="home.html">Home</a></nav>`

*`<main>`*
- **What it does:** Identifies the main content of a webpage.
- **When to use it:** When separating primary content from navigation and other surrounding content.
- **Example:** `<main><p>Main content</p></main>`

*`<section>`*
- **What it does:** Groups related content.
- **When to use it:** When dividing a webpage into meaningful sections.
- **Example:** `<section><h2>About Us</h2></section>`

*`<footer>`*
- **What it does:** Defines footer information.
- **When to use it:** When adding copyright information or footer links.
- **Example:** `<footer>Copyright 2026</footer>`

---

## Forms and Inputs

*`<form>`*
- **What it does:** Groups controls used to collect and submit information.
- **When to use it:** When creating login forms, contact forms or registration pages.
- **Example:** `<form action="/submit" method="post">...</form>`

*`<input>`*
- **What it does:** Creates an input field.
- **When to use it:** When collecting usernames, passwords, email addresses or other information.
- **Example:** `<input type="email" name="email">`

*`<label>`*
- **What it does:** Provides a description for a form control.
- **When to use it:** When identifying what information users should enter.
- **Example:** `<label for="email">Email:</label>`

*`<textarea>`*
- **What it does:** Creates a multi-line text field.
- **When to use it:** When collecting longer messages or comments.
- **Example:** `<textarea name="message"></textarea>`

*`<button>`*
- **What it does:** Creates a clickable button.
- **When to use it:** When submitting forms or triggering actions.
- **Example:** `<button type="submit">Submit</button>`

---

## Tables

*`<table>`*
- **What it does:** Creates a table.
- **When to use it:** When displaying structured information in rows and columns.
- **Example:** `<table><tr><td>Jay</td></tr></table>`

*`<tr>`*
- **What it does:** Creates a table row.
- **When to use it:** When adding another row of information.
- **Example:** `<tr><td>Data</td></tr>`

*`<th>`*
- **What it does:** Creates a table header cell.
- **When to use it:** When labelling columns or rows.
- **Example:** `<th>Name</th>`

*`<td>`*
- **What it does:** Creates a standard table cell.
- **When to use it:** When displaying information within a table.
- **Example:** `<td>Jay</td>`

---

## External Resources

*`<link>`*
- **What it does:** Connects an external resource to the webpage.
- **When to use it:** When loading an external CSS stylesheet.
- **Example:** `<link rel="stylesheet" href="style.css">`

*`<style>`*
- **What it does:** Allows CSS to be written inside an HTML document.
- **When to use it:** When applying styles without a separate CSS file.
- **Example:** `<style>p { color: blue; }</style>`

*`<script>`*
- **What it does:** Adds or loads JavaScript.
- **When to use it:** When making a webpage interactive.
- **Example:** `<script src="script.js" defer></script>`

*`<!-- Comment -->`*
- **What it does:** Adds notes that aren't displayed on the webpage.
- **When to use it:** When documenting sections of HTML.
- **Example:** `<!-- Navigation section -->`

---

# CSS

CSS controls how HTML elements look. It determines colours, fonts, spacing, positioning, layouts, borders and animations.

CSS works by selecting HTML elements and applying styling properties.

---

## Colours and Backgrounds

*`color`*
- **What it does:** Changes the colour of text.
- **When to use it:** When changing heading or paragraph colours.
- **Example:** `color: blue;`

*`background-color`*
- **What it does:** Changes an element's background colour.
- **When to use it:** When styling buttons, sections or webpage backgrounds.
- **Example:** `background-color: lightblue;`

*`background-image`*
- **What it does:** Displays an image as a background.
- **When to use it:** When adding background images to webpage sections.
- **Example:** `background-image: url("background.jpg");`

*`opacity`*
- **What it does:** Controls an element's transparency.
- **When to use it:** When making elements partially transparent.
- **Example:** `opacity: 0.5;`

---

## Text and Fonts

*`font-family`*
- **What it does:** Changes the font used for text.
- **When to use it:** When applying a consistent font across a website.
- **Example:** `font-family: Arial, sans-serif;`

*`font-size`*
- **What it does:** Changes text size.
- **When to use it:** When adjusting headings or paragraphs.
- **Example:** `font-size: 20px;`

*`font-weight`*
- **What it does:** Controls how bold text appears.
- **When to use it:** When making headings or important text stand out.
- **Example:** `font-weight: bold;`

*`text-align`*
- **What it does:** Controls horizontal text alignment.
- **When to use it:** When centring headings or aligning paragraphs.
- **Example:** `text-align: center;`

*`text-decoration`*
- **What it does:** Adds or removes decorative lines from text.
- **When to use it:** When removing underlines from hyperlinks.
- **Example:** `text-decoration: none;`

*`line-height`*
- **What it does:** Controls spacing between lines of text.
- **When to use it:** When improving paragraph readability.
- **Example:** `line-height: 1.5;`

---

## Spacing and Sizing

*`margin`*
- **What it does:** Adds space outside an element.
- **When to use it:** When separating elements from one another.
- **Example:** `margin: 20px;`

*`padding`*
- **What it does:** Adds space inside an element.
- **When to use it:** When creating space between content and its border.
- **Example:** `padding: 15px;`

*`width`*
- **What it does:** Controls an element's width.
- **When to use it:** When setting the size of containers, images or buttons.
- **Example:** `width: 300px;`

*`height`*
- **What it does:** Controls an element's height.
- **When to use it:** When defining the height of containers or images.
- **Example:** `height: 200px;`

*`max-width`*
- **What it does:** Limits how wide an element can become.
- **When to use it:** When making layouts responsive.
- **Example:** `max-width: 800px;`

---

## Borders and Appearance

*`border`*
- **What it does:** Adds a border around an element.
- **When to use it:** When outlining buttons, images or containers.
- **Example:** `border: 2px solid black;`

*`border-radius`*
- **What it does:** Rounds an element's corners.
- **When to use it:** When creating rounded buttons or cards.
- **Example:** `border-radius: 10px;`

*`box-shadow`*
- **What it does:** Adds a shadow around an element.
- **When to use it:** When creating depth around cards or buttons.
- **Example:** `box-shadow: 2px 2px 5px gray;`

---

## Layout and Positioning

*`display`*
- **What it does:** Controls how an element participates in page layout.
- **When to use it:** When changing how elements appear or are arranged.
- **Example:** `display: flex;`

*`flex-direction`*
- **What it does:** Controls the direction of items in a Flexbox container.
- **When to use it:** When arranging items horizontally or vertically.
- **Example:** `flex-direction: column;`

*`justify-content`*
- **What it does:** Aligns items along the main axis of a Flexbox container.
- **When to use it:** When centring or spacing navigation buttons.
- **Example:** `justify-content: center;`

*`align-items`*
- **What it does:** Aligns items along the cross axis of a Flexbox container.
- **When to use it:** When vertically aligning items in a horizontal Flexbox layout.
- **Example:** `align-items: center;`

*`gap`*
- **What it does:** Adds spacing between items in Flexbox or Grid layouts.
- **When to use it:** When separating cards or navigation items.
- **Example:** `gap: 20px;`

*`position`*
- **What it does:** Controls how an element is positioned.
- **When to use it:** When creating sticky headers or positioning elements relative to containers.
- **Example:** `position: relative;`

*`z-index`*
- **What it does:** Controls stacking order for positioned elements and other applicable stacking contexts.
- **When to use it:** When ensuring menus appear above other content.
- **Example:** `z-index: 10;`

---

## CSS Selectors

*`Element selector`*
- **What it does:** Selects all HTML elements of a particular type.
- **When to use it:** When styling every paragraph on a webpage.
- **Example:** `p { color: blue; }`

*`Class selector .`*
- **What it does:** Selects elements with a particular class.
- **When to use it:** When applying the same styling to multiple elements.
- **Example:** `.button { background-color: blue; }`

*`ID selector #`*
- **What it does:** Selects an element with a specific ID.
- **When to use it:** When targeting a uniquely identified element.
- **Example:** `#header { background-color: black; }`

*`Hover selector :hover`*
- **What it does:** Applies styling when the pointer hovers over an element.
- **When to use it:** When changing a button's appearance on hover.
- **Example:** `button:hover { background-color: green; }`

---

## Responsive Design

*`@media`*
- **What it does:** Applies CSS only when specified conditions are met.
- **When to use it:** When adjusting layouts for mobile devices.
- **Example:**

  ```css
  @media (max-width: 600px) {
    body {
      font-size: 14px;
    }
  }
  ```

*`grid-template-columns`*
- **What it does:** Defines column sizes in a CSS Grid layout.
- **When to use it:** When creating multi-column layouts.
- **Example:** `grid-template-columns: 1fr 1fr;`

*`transition`*
- **What it does:** Makes changes between CSS property values happen smoothly.
- **When to use it:** When animating button colour changes.
- **Example:** `transition: background-color 0.3s;`

---

# JavaScript

JavaScript (JS)

JavaScript adds behaviour and interactivity to websites.

It allows you to respond to button clicks, validate forms, update webpage content, process data and communicate with servers.

---

## Variables

*`let`*
- **What it does:** Creates a variable whose value can change.
- **When to use it:** When storing information that needs updating.
- **Example:** `let score = 10;`

*`const`*
- **What it does:** Creates a variable binding that cannot be reassigned.
- **When to use it:** When storing values that won't need reassignment.
- **Example:** `const name = "Jay";`

*`var`*
- **What it does:** Declares a variable using older JavaScript syntax.
- **When to use it:** Mainly when reading or maintaining older JavaScript code.
- **Example:** `var age = 25;`

**Tip:** Prefer `let` and `const` in modern JavaScript.

---

## Data Types

*`String`*
- **What it does:** Stores text.
- **When to use it:** When storing usernames, messages or other text.
- **Example:** `let username = "Jay";`

*`Number`*
- **What it does:** Stores numeric values.
- **When to use it:** When performing calculations.
- **Example:** `let age = 25;`

*`Boolean`*
- **What it does:** Stores either true or false.
- **When to use it:** When tracking whether a condition is met.
- **Example:** `let loggedIn = true;`

*`Array`*
- **What it does:** Stores multiple values in an ordered collection.
- **When to use it:** When managing lists of items.
- **Example:** `let fruits = ["Apple", "Orange", "Banana"];`

*`Object`*
- **What it does:** Stores information using named properties.
- **When to use it:** When grouping related information about something.
- **Example:** `let user = {name: "Jay", age: 25};`

*`null`*
- **What it does:** Represents an intentionally empty value.
- **When to use it:** When a variable should explicitly contain no value.
- **Example:** `let selectedUser = null;`

*`undefined`*
- **What it does:** Represents a value that hasn't been assigned.
- **When to use it:** When checking whether information is missing.
- **Example:** `let result;`

---

## Operators

*`+`*
- **What it does:** Adds numbers or joins strings.
- **When to use it:** When calculating totals or combining text.
- **Example:** `let total = 5 + 3;`

*`-`*
- **What it does:** Subtracts numbers.
- **When to use it:** When calculating differences.
- **Example:** `let remaining = 10 - 3;`

*`*`*
- **What it does:** Multiplies numbers.
- **When to use it:** When calculating totals or prices.
- **Example:** `let total = 5 * 4;`

*`/`*
- **What it does:** Divides numbers.
- **When to use it:** When calculating averages.
- **Example:** `let average = 100 / 4;`

*`===`*
- **What it does:** Checks whether two values are equal in value and type.
- **When to use it:** When comparing values in conditions.
- **Example:** `age === 18`

*`!==`*
- **What it does:** Checks whether two values are not strictly equal.
- **When to use it:** When checking for differences.
- **Example:** `age !== 18`

*`&&`*
- **What it does:** Represents logical AND.
- **When to use it:** When multiple conditions must be true.
- **Example:** `age >= 18 && loggedIn`

*`||`*
- **What it does:** Represents logical OR.
- **When to use it:** When at least one condition must be true.
- **Example:** `isAdmin || isManager`

---

## Conditions

*`if`*
- **What it does:** Runs code when a condition is true.
- **When to use it:** When checking whether a user meets a requirement.
- **Example:**

  ```javascript
  if (age >= 18) {
    console.log("Access granted");
  }
  ```

*`else`*
- **What it does:** Runs alternative code when the preceding condition is false.
- **When to use it:** When providing an alternative outcome.
- **Example:**

  ```javascript
  if (age >= 18) {
    console.log("Adult");
  } else {
    console.log("Under 18");
  }
  ```

*`switch`*
- **What it does:** Selects code to execute based on a value.
- **When to use it:** When handling several possible options.
- **Example:**

  ```javascript
  switch (day) {
    case "Monday":
      console.log("Start of week");
      break;
    default:
      console.log("Another day");
  }
  ```

---

## Loops

*`for`*
- **What it does:** Repeats code a specified number of times.
- **When to use it:** When processing items using a counter.
- **Example:**

  ```javascript
  for (let i = 0; i < 5; i++) {
    console.log(i);
  }
  ```

*`while`*
- **What it does:** Repeats code while a condition remains true.
- **When to use it:** When the number of repetitions isn't known in advance.
- **Example:**

  ```javascript
  let count = 0;
   
  while (count < 5) {
    console.log(count);
    count++;
  }
  ```

*`forEach()`*
- **What it does:** Runs a function for each item in an array.
- **When to use it:** When processing a list of values.
- **Example:**

  ```javascript
  let fruits = ["Apple", "Orange"];
   
  fruits.forEach(fruit => {
    console.log(fruit);
  });
  ```

---

## Functions

*`function`*
- **What it does:** Defines reusable code.
- **When to use it:** When the same operation needs to be performed multiple times.
- **Example:**

  ```javascript
  function greet() {
    console.log("Hello!");
  }
   
  greet();
  ```

*`Arrow function =>`*
- **What it does:** Provides a shorter syntax for defining functions.
- **When to use it:** When writing callbacks or concise functions.
- **Example:**

  ```javascript
  const greet = () => {
    console.log("Hello!");
  };
  ```

*`return`*
- **What it does:** Sends a value back from a function.
- **When to use it:** When a function needs to produce a result.
- **Example:**

  ```javascript
  function add(a, b) {
    return a + b;
  }
  ```

---

## Working with HTML

*`document.getElementById()`*
- **What it does:** Finds an HTML element using its ID.
- **When to use it:** When targeting a specific element to read or update it.
- **Example:** `document.getElementById("title");`

*`document.querySelector()`*
- **What it does:** Finds the first HTML element matching a CSS selector.
- **When to use it:** When selecting elements using classes, IDs or tag names.
- **Example:** `document.querySelector(".button");`

*`textContent`*
- **What it does:** Reads or changes the text inside an element.
- **When to use it:** When updating webpage text dynamically.
- **Example:** `document.getElementById("title").textContent = "Welcome";`

*`innerHTML`*
- **What it does:** Reads or replaces an element's HTML content.
- **When to use it:** When inserting trusted HTML markup dynamically.
- **Example:** `document.getElementById("box").innerHTML = "<strong>Hello</strong>";`

**Important:** Avoid inserting untrusted user input through `innerHTML`, as this can create security vulnerabilities.

*`addEventListener()`*
- **What it does:** Listens for events such as clicks or keyboard input.
- **When to use it:** When making buttons or forms interactive.
- **Example:**

  ```javascript
  document.querySelector("button").addEventListener("click", () => {
    alert("Button clicked!");
  });
  ```

---

## Useful JavaScript Functions

*`console.log()`*
- **What it does:** Prints information to the browser's developer console.
- **When to use it:** When debugging JavaScript or checking variable values.
- **Example:** `console.log("Hello World");`

*`alert()`*
- **What it does:** Displays a popup message.
- **When to use it:** When showing a simple notification.
- **Example:** `alert("Welcome!");`

*`prompt()`*
- **What it does:** Displays a popup asking the user to enter text.
- **When to use it:** When collecting simple input during testing or demonstrations.
- **Example:** `let name = prompt("Enter your name");`

*`parseInt()`*
- **What it does:** Converts the beginning of a string into an integer where possible.
- **When to use it:** When converting numeric text into whole numbers.
- **Example:** `parseInt("25", 10);`

*`Math.random()`*
- **What it does:** Generates a random number between 0 (inclusive) and 1 (exclusive).
- **When to use it:** When creating random selections or simple games.
- **Example:** `Math.random();`

*`setTimeout()`*
- **What it does:** Runs a function after a specified delay.
- **When to use it:** When delaying an action.
- **Example:**

  ```javascript
  setTimeout(() => {
    console.log("Three seconds passed");
  }, 3000);
  ```

---

## Working with Arrays

*`.push()`*
- **What it does:** Adds an item to the end of an array.
- **When to use it:** When adding new items to a list.
- **Example:** `fruits.push("Grape");`

*`.pop()`*
- **What it does:** Removes the last item from an array.
- **When to use it:** When removing the most recently added item.
- **Example:** `fruits.pop();`

*`.includes()`*
- **What it does:** Checks whether an array contains a particular value.
- **When to use it:** When checking whether an item exists in a list.
- **Example:** `fruits.includes("Apple");`

*`.filter()`*
- **What it does:** Creates a new array containing items that pass a condition.
- **When to use it:** When filtering search results or lists.
- **Example:**

  ```javascript
  let numbers = [1, 2, 3, 4, 5];
   
  let results = numbers.filter(number => number > 3);
  ```

*`.map()`*
- **What it does:** Creates a new array by transforming each item.
- **When to use it:** When changing the format or value of multiple items.
- **Example:**

  ```javascript
  let numbers = [1, 2, 3];
   
  let doubled = numbers.map(number => number * 2);
  ```

---

## Fetching Data

*`fetch()`*
- **What it does:** Makes HTTP requests to retrieve or send data.
- **When to use it:** When communicating with APIs or web services.
- **Example:**

  ```javascript
  fetch("/api/users")
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error(error));
  ```

*`async`*
- **What it does:** Declares an asynchronous function that returns a Promise.
- **When to use it:** When writing functions that perform asynchronous operations.
- **Example:**

  ```javascript
  async function getData() {
    return "Hello";
  }
  ```

*`await`*
- **What it does:** Waits for a Promise to settle inside an async function or supported module context.
- **When to use it:** When waiting for API responses or other asynchronous operations.
- **Example:**

  ```javascript
  async function getData() {
    const response = await fetch("/api/users");
    const data = await response.json();
    console.log(data);
  }
  ```

---

## How HTML, CSS and JavaScript Work Together

HTML creates:
- Username field
- Password field
- Login button

CSS controls:
- Button colour
- Font size
- Spacing between fields
- Position of the login form

JavaScript handles:
- Detecting when the login button is clicked
- Checking whether required fields are empty
- Displaying validation messages
- Sending login information to a server

---

## Where each language is written

| Language | Typical file | Purpose |
| --- | --- | --- |
| HTML | `index.html` | Page structure |
| CSS | `style.css` | Page appearance |
| JavaScript | `script.js` | Page behaviour |
