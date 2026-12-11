# Pseudocode for hello.py

## Goal

Ask the user for their name and greet them by name, with a greeting that matches the time of day.

## Steps

1. Import the datetime tool
2. Ask the user "What is your name?" and store the answer in `name`
3. Remove extra spaces from the start and end of `name`
4. While `name` is empty:
    1. Ask the user to type their name again
    2. Store the answer in `name` and remove extra spaces
5. Get the current hour (0-23) and store it in `hour`
6. If `hour` is less than 12, set `greeting` to "Good morning"
7. Otherwise, if `hour` is less than 18, set `greeting` to "Good afternoon"
8. Otherwise, set `greeting` to "Good evening"
9. Print the `greeting`, the `name`, and a welcome message

## Example

Input: `Sam` at 9:00 AM

Output: `Good morning, Sam! Welcome to the command line.`
