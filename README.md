# Buffs Menu Planner

**A student-built Python project for exploring CU Boulder dining hall menus, planning meals between classes, and studying campus food waste.**

[Browse the sample menu](nutrislice_menu_village-center-dining_2025-11-15.csv) · [View the Python scraper](scraper.py) · [Explore the food waste idea](#how-it-could-help-reduce-food-waste) · [See the roadmap](#roadmap)

## Why I built this

I'm a student at CU Boulder, and I've seen other students struggle with a pretty ordinary question: **What should I eat today?** If you have a short break between classes, going through menus for different dining halls takes time. Sometimes you get to the dining hall and only then realize there isn't much available that fits what you wanted to eat. That can make it harder to find a vegetarian meal, work around a dietary preference, or put together a balanced lunch on a busy day.

I've also noticed how much food can be left over in dining halls. As a student, I can see that food is going unused, and I wanted to explore what information would help us understand why. Those two observations got me interested in building something with campus dining data that could eventually help both students and dining staff.

I started with the part I could build and test myself. I wrote a Python scraper that collects menu data from Nutrislice and exports it to a CSV. The sample in this repository comes from Village Center Dining and shows what the project produces today.

## Try it with the sample menu

1. Open the [Village Center Dining sample](nutrislice_menu_village-center-dining_2025-11-15.csv).
2. Browse the entries on GitHub or download the CSV and open it in a spreadsheet.
3. Pick a meal you would want to plan and see what you can learn from the available entries. If you're building something with the data, use the sample to see which information the scraper captures.

| File | What you'll find |
| --- | --- |
| [scraper.py](scraper.py) | The Python code that retrieves Nutrislice menu data and exports it to a CSV |
| [Village Center Dining sample](nutrislice_menu_village-center-dining_2025-11-15.csv) | An example export for November 15, 2025 |

## How it works

1. **Retrieve the menu.** The Python scraper gets menu data from Nutrislice.
2. **Export the data.** The scraper writes the results to a CSV that can be opened in a spreadsheet or read by another program.
3. **Build on the output.** An export gives a future dashboard or analysis something to work with. With exports from multiple locations and days, a student could compare dining halls, or a developer could explore how campus menus change throughout the week.

## What a student-facing tool could look like

My goal is to build a dashboard that answers the questions students actually have before they leave for lunch. It would start with the dining hall, date, and meal period. From there, students could compare what's available and decide where to go based on their schedule and what they want to eat.

<details>
<summary><strong>I have 25 minutes between classes. Where should I eat?</strong></summary>

A student could see lunch options across dining locations in one place, then decide which dining hall makes sense for their route and the time they have. They could make that decision before walking over.

</details>

<details>
<summary><strong>Can I find a meal that fits how I eat?</strong></summary>

If the menu data includes reliable dietary labels, the dashboard could make it easier to find options such as vegetarian meals. With reliable nutrition information, it could also help students compare items based on goals like getting more protein or fiber.

</details>

<details>
<summary><strong>How could this make it easier to eat balanced meals?</strong></summary>

A student could look at the menu ahead of time and see what entrée, sides, and other options are available. Having a few minutes to think about what to put together can make meal planning more practical during a busy week.

</details>

## How it could help reduce food waste

I want to explore whether historical menus could help dining staff understand which meals tend to produce leftovers. The next step would be to pair menu history with records of how much food was prepared, served, and left over. The menu identifies what was offered on a given day. The preparation and leftover records show how much of it went unused.

| Question | How dining staff could use the answer |
| --- | --- |
| Does a dish regularly have more leftovers than expected? | Try preparing a smaller first batch and making more as needed. |
| Are leftovers higher on certain days or during certain meal periods? | Adjust how much food is prepared for those periods and track the results. |
| Did a change actually reduce unused food? | Compare leftovers across similar services before and after the change. |
| Did smaller batches cause a dish to run out too early? | Look at availability alongside leftovers when deciding how much to prepare. |

For example, suppose an entrée consistently has more leftovers on Friday evenings. Staff could try putting out a smaller batch at the start of service and preparing more as needed. After several comparable Fridays, they could look at how much food was left over and whether students were still able to get the entrée. The goal would be to reduce waste while keeping enough food available throughout the meal.

I would start with simulated records to build and test the analysis. A future collaboration with campus dining could make it possible to evaluate the same approach with aggregate dining records.

## Who could use this

- **CU Boulder students** could use a future dashboard to compare meals, plan around class, and find options that fit their preferences.
- **Campus dining staff** could use a future analysis to test whether changes to batch sizes or preparation reduce leftovers.
- **Student developers and researchers** can use the scraper and sample export as a starting point for dining dashboards, meal-planning projects, or campus food studies.

## Roadmap

- [x] Write a Python scraper that retrieves dining menu data from Nutrislice.
- [x] Export and share a sample menu from Village Center Dining.
- [ ] Collect menus from more CU Boulder dining locations and dates.
- [ ] Document which fields are available and handle missing menu information.
- [ ] Build a mobile-friendly dashboard for comparing meals across dining halls.
- [ ] Get feedback from students on what would help them decide where and what to eat.
- [ ] Add dietary filters where reliable menu labels are available.
- [ ] Prototype a food waste analysis using simulated preparation and leftover records.
- [ ] Explore a pilot with campus dining if aggregate records are available.

## Feedback

If you're a CU Boulder student, I'd like to hear what you check before you decide where to eat. Do you usually look for a certain kind of meal, check multiple dining halls, or choose based on how much time you have? If there's something you regularly struggle to find on a dining menu, that would help me decide what to build first.

Use the **Issues** tab to share an idea, request a feature, or report a problem with the sample data or scraper.
