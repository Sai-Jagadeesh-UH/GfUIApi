from nicegui import ui


def add_chip(chip_container: ui.card_section, label_input: str, color: str = "blue"):
    """Dynamically adds a new chip to the specified container."""
    # if label:
    with chip_container:
        # Create a new chip element inside the container
        # for i in range()
        ui.chip(label_input, icon="label", color=color, removable=True).classes(
            "flex-1"
        )
    # label_input.value = '' # Clear the input field after adding

    # Manually update the container since we added a child outside a @ui.refreshable function
    chip_container.update()


parent_selections = set()
state_selections = set()
date_selections = set()
period_selections = set()


def root_layout():
    parent_section = None

    # Header
    with (
        ui.header(elevated=True)
        .style("background-color: #21274a")
        .classes("items-center justify-between h-25")
    ):
        with ui.element("div").classes("bg-[#21274a] w-full h-full"):
            ui.image(
                "/home/sai/Documents/Coding/Python/NiceguiPractice/GasFundiesLogo.webp"
            ).props("fit=contain").classes("w-full h-full")

        # with ui.row().classes('bg-[#21274a] w-full'):
        #     ui.button(on_click=lambda: left_drawer.toggle(), icon='menu').props('flat color=white')

        # ui.label('Persistent Header')
        # ui.button(on_click=lambda: left_drawer.toggle(), icon='menu').props('flat color=white')

    with ui.right_drawer(fixed=True, elevated=True, bottom_corner=True).style(
        "background-color: #d7e3f4"
    ) as right_drawer:
        ui.label("Meters Selected").classes("text-lg font-bold")
        ui.separator()

        with (
            ui.card()
            .classes(
                "w-full h-30 items-center shadow-md hover:shadow-lg transition duration-150 ease-in-out cursor-pointer"
            )
            .tight() as card_var
        ):
            ui.label("Parent Pipes")
            with ui.card().tight():
                parent_section = ui.card_section().classes("flex")

    # Sidebar/Left Drawer
    with ui.left_drawer(fixed=True, elevated=True, bottom_corner=True).style(
        "background-color: #d7e3f4"
    ) as left_drawer:
        ui.label("Pipes Available").classes("text-lg font-bold")
        ui.separator()

        with ui.card().classes(
            "w-full h-30 items-center shadow-md hover:shadow-lg transition duration-150 ease-in-out cursor-pointer"
        ) as card_var:
            card_var.on(
                "click", lambda: add_chip(parent_section, label_input="Enbridge")
            )
            ui.image(
                "/home/sai/Documents/Coding/Python/NiceguiPractice/images/Enbridge-Logo.wine.svg"
            )

        with ui.card().classes(
            "w-full h-30 items-center shadow-md hover:shadow-lg transition duration-150 ease-in-out cursor-pointer"
        ) as card_var:
            card_var.on(
                "click", lambda: add_chip(parent_section, label_input="Kinder Morgan")
            )
            ui.image(
                "/home/sai/Documents/Coding/Python/NiceguiPractice/images/Kinder_Morgan_logo.svg"
            )

        with ui.card().classes(
            "w-full h-30 items-center shadow-md hover:shadow-lg transition duration-150 ease-in-out cursor-pointer"
        ) as card_var:
            card_var.on(
                "click", lambda: add_chip(parent_section, label_input="TC_Energy")
            )
            ui.image("images/TC_Energy-Logo.wine.svg")

            # card_var.on('click', lambda: print('Enbridge'))
            # ui.image('/home/sai/Documents/Coding/Python/NiceguiPractice/images/Enbridge-Logo.wine.svg')

    #     with ui.card().classes('w-full h-30 items-center shadow-md hover:shadow-lg transition duration-150 ease-in-out cursor-pointer') as card_var:
    #         card_var.on('click', lambda: print('Kinder_Morgan'))
    #         ui.image('/home/sai/Documents/Coding/Python/NiceguiPractice/images/Kinder_Morgan_logo.svg')

    #     with ui.card().classes('w-full h-30 items-center shadow-md hover:shadow-lg transition duration-150 ease-in-out cursor-pointer') as card_var:
    #         card_var.on('click', lambda: print('TC_Energy'))
    #         ui.image('images/TC_Energy-Logo.wine.svg')

    # with ui.link(target='/').classes('no-underline block mb-4'):
    # with ui.card().classes('w-full shadow-md hover:shadow-lg transition duration-150 ease-in-out cursor-pointer') as card_var:
    #     card_var.on('click', lambda: print('Card One'))
    #     ui.image(source='picsum.photos').classes('w-full h-auto')

    # Menu links that change the sub-page content
    # ui.link('Main Page', '/').classes('text-blue-600 hover:text-blue-800')
    # ui.link('Other Page', '/other').classes('text-blue-600 hover:text-blue-800')
    # ui.link('Another Page', '/another').classes('text-blue-600 hover:text-blue-800')

    # Footer
    with (
        ui.footer(elevated=True, fixed=False)
        # .style("background-color: #3874c8")
        .classes("items-top justify-center h-6 bg-black-900 py-1")
    ):
        ui.label("GasFundies LLC @2023")

    # Content Area (uses sub_pages for dynamic content)
    # The dictionary maps URL routes to content builder functions
    ui.sub_pages(
        {
            "/": main_content,
            "/other": other_content,
            "/another": another_content,
        }
    )


def main_content():
    """Function to build the content for the main page."""
    ui.label("Welcome to the Main Content Page!").classes("text-xl m-4")
    [ui.label(f"Line {i}") for i in range(100)]  # Example of scrollable content


def other_content():
    """Function to build the content for the 'other' page."""
    ui.label("This is the Other Page Content.").classes("text-xl m-4")
    ui.icon("face", size="xl").classes("m-4")


def another_content():
    """Function to build the content for the 'another' page."""
    ui.label("You found the Another Page Content!").classes("text-xl m-4")
    ui.button("Click me", on_click=lambda: ui.notify("Button clicked!")).classes("m-4")


# Use a page decorator to apply the layout to the root path
@ui.page("/")
def index_page():
    root_layout()


# Run the UI
ui.run(port=8081)
