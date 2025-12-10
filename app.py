import gradio as gr


def parse_number_list(text: str):
    """
    Convert a user string like '1, 4, 5, 10' or '1 4 5 10'
    into a list of integers. Raises ValueError on bad input.
    """
    if not text or text.strip() == "":
        raise ValueError("Please enter at least one number.")

    # Allow commas or spaces (or both) as separators
    raw = text.replace(",", " ")
    parts = [p for p in raw.split() if p.strip() != ""]

    numbers = []
    for p in parts:
        try:
            numbers.append(int(p))
        except ValueError:
            raise ValueError(f"'{p}' is not a valid integer.")
    return numbers


def binary_search_steps(numbers, target):
    """
    Perform binary search on a sorted list of numbers and return:
      - a markdown string describing each step
      - the number of steps (how many times we checked the middle)
      - a boolean indicating whether the target was found
    """
    steps = []
    left, right = 0, len(numbers) - 1
    step_count = 0  # how many times we compute/check 'mid'

    steps.append(f"Sorted list: `{numbers}`")
    steps.append(f"Target: `{target}`\n")

    while left <= right:
        mid = (left + right) // 2
        mid_val = numbers[mid]
        step_count += 1

        steps.append(
            f"### Step {step_count}\n"
            f"- Current range indices: **left = {left}**, **right = {right}**\n"
            f"- Values in range: `{numbers[left:right+1]}`\n"
            f"- Middle index: **mid = {mid}** (value = **{mid_val}**)"
        )

        if mid_val == target:
            steps.append(
                f"# ✅ **Found {target} at index {mid}.**\n"
                f"# Binary search stops here because the target was found."
            )
            return "\n\n".join(steps), step_count, True

        if mid_val < target:
            steps.append(
                f"- Since **{mid_val} < {target}**, we discard the **left half** "
                f"including `mid`, and search the **right half**.\n"
                f"- New search range: indices `{mid + 1}` to `{right}`."
            )
            left = mid + 1
        else:
            steps.append(
                f"- Since **{mid_val} > {target}**, we discard the **right half** "
                f"including `mid`, and search the **left half**.\n"
                f"- New search range: indices `{left}` to `{mid - 1}`."
            )
            right = mid - 1

        steps.append("")  # blank line between steps

    steps.append(
        f"# ❌ **{target} is not in the list.**\n"
        f"# Binary search stops when left > right."
    )
    return "\n\n".join(steps), step_count, False


def run_binary_search(list_text, target_text, auto_sort, guess_text):
    """
    Wrapper used by the Gradio UI.
    - Parses user input
    - (Optionally) sorts the list
    - Runs binary search
    - Picks a success or failure sound based on result
    - Compares the actual number of steps with the user's guess
    - Returns explanation + guess feedback + sound file path
    """
    # Validate target
    try:
        target = int(target_text)
    except ValueError:
        return "⚠️ Please enter a valid integer for the **target**.", None

    # Parse list of numbers
    try:
        numbers = parse_number_list(list_text)
    except ValueError as e:
        return f"⚠️ {e}", None

    original = numbers.copy()

    # Parse guess (optional)
    user_guess = None
    guess_feedback = ""
    if guess_text is not None and str(guess_text).strip() != "":
        try:
            user_guess = int(str(guess_text).strip())
        except ValueError:
            guess_feedback = (
                "\n\n⚠️ Your guess could not be read as an integer, "
                "so it was ignored.\n"
            )

    # Handle sorting
    if auto_sort:
        numbers.sort()
        sort_info = (
            "### List preparation\n"
            f"The list was automatically sorted for you.\n\n"
            f"- Original: `{original}`\n"
            f"- Sorted: `{numbers}`\n\n"
        )
    else:
        # Check if already sorted (non-decreasing)
        if any(numbers[i] > numbers[i + 1] for i in range(len(numbers) - 1)):
            return (
                "⚠️ For binary search, the list must be sorted in **non-decreasing** order.\n"
                "You can either:\n"
                "1. Sort the list yourself and try again, **or**\n"
                "2. Check the 'Automatically sort the list' box.",
                None,
            )
        sort_info = "### List preparation\nThe list is already sorted.\n\n"

    # Run binary search
    steps_markdown, actual_steps, found = binary_search_steps(numbers, target)

    # Build guess feedback
    if user_guess is not None:
        if user_guess == actual_steps:
            guess_feedback += (
                f"\n\n---\n\n🎯 **Great guess!**\n\n"
                f"It took exactly **{actual_steps} step(s)**, "
                f"just like you predicted."
            )
        else:
            diff = abs(actual_steps - user_guess)
            guess_feedback += (
                f"\n\n---\n\n📊 **Guess vs Reality**\n\n"
                f"- Your guess: **{user_guess}** step(s)\n"
                f"- Actual: **{actual_steps}** step(s)\n"
                f"- Difference: **{diff}** step(s)\n"
            )
    else:
        guess_feedback += (
            "\n\n---\n\nℹ️ You didn't enter a guess for the number of steps. "
            "Try guessing next time to test your intuition!"
        )

    # Choose sound file
    if found:
        sound_file = "sample_confirm_accept02_kofi_by_miraclei-364180.wav"
    else:
        sound_file = "fail-234710.wav"

    return sort_info + steps_markdown + guess_feedback, sound_file


# ---- Gradio UI ----

with gr.Blocks(title="Binary Search Visualizer", css=".hidden-audio {display: none;}") as demo:
    gr.Markdown(
        """
# Binary Search Guesser

Enter a list of integers and a target value.
This app will walk you through **binary search** step by step.

- Separate numbers with commas or spaces.
- Optionally, let the app sort the list for you.
        """
    )

    with gr.Row():
        list_input = gr.Textbox(
            label="List of integers",
            placeholder="Example: 1, 3, 4, 7, 9, 10",
            lines=1,
        )
        target_input = gr.Textbox(
            label="Target integer to search for",
            placeholder="Example: 7",
            lines=1,
        )

    gr.Markdown(
        """
You can also **guess how many steps** the algorithm will take
(how many middle checks) to see if you guess correctly!
        """
    )

    guess_input = gr.Textbox(
        label="Your guess: number of steps (optional)",
        placeholder="Example: 3",
        lines=1,
    )

    auto_sort_checkbox = gr.Checkbox(
        label="Automatically sort the list (recommended)",
        value=True,
    )

    run_button = gr.Button("Run Binary Search")

    output_markdown = gr.Markdown(
        label="Search steps & guess result",
        value="The step-by-step explanation will appear here.",
    )

    output_audio = gr.Audio(
        label="Completion sound",
        autoplay=True,
        elem_classes=['hidden-audio']
    )

    run_button.click(
        fn=run_binary_search,
        inputs=[list_input, target_input, auto_sort_checkbox, guess_input],
        outputs=[output_markdown, output_audio],
    )


if __name__ == "__main__":
    demo.launch()