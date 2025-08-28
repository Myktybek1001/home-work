import flet as ft
from db import main_db



def main(page: ft.Page):
    page.title = "список дел"
    sort_descending = True  

    task_list = ft.Column()
    filter_type = "all"


    def toggle_sort(_):
        nonlocal sort_descending
        sort_descending = not sort_descending
        load_tasks()

    sort_button = ft.ElevatedButton("Сортировка по дате", on_click=toggle_sort)


    def load_tasks():
        task_list.controls.clear()
        tasks = main_db.get_tasks(filter_type)
        tasks.sort(key=lambda x: x[3], reverse=sort_descending)  
        for task_id, text, completed, created_at in tasks:
            task_list.controls.append(create_task_row(task_id, text, completed, created_at))
        page.update()

    def create_task_row(task_id, text, completed, created_at):
        task_field = ft.TextField(value=text, read_only=True, expand=True)
        task_checkbox = ft.Checkbox(value=bool(completed), on_change=lambda e: toggle_task(task_id, e.control.value))

        def enable_edit(_):
            task_field.read_only = False
            task_field.update()

        def save_task(_):
            main_db.update_task(task_id, new_task=task_field.value)
            task_field.read_only = True
            task_field.update()
            page.update()

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)
        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_task)
        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e: delete_task(task_id))

        return ft.Row([
            task_checkbox,
            ft.Column([
                task_field,
                ft.Text(f"Создано: {created_at}", size=12, )
            ], expand=True),
            edit_button,
            save_button,
            delete_button
        ], alignment=ft.MainAxisAlignment.START)

    def add_task(_):
        if not task_input.value.strip():
            page.snack_bar = ft.SnackBar(ft.Text("Введите текст задачи!"))
            page.snack_bar.open = True
            page.update()
            return
        if len(task_input.value) > 100:
            page.snack_bar = ft.SnackBar(ft.Text("Задача не должна превышать 100 символов!"))
            page.snack_bar.open = True
            page.update()
            return
        task_id, created_at = main_db.add_task(task_input.value.strip())
        task_list.controls.append(create_task_row(task_id, task_input.value.strip(), 0, created_at))
        task_input.value = ""
        page.update()

    def toggle_task(task_id, is_completed):
        main_db.update_task(task_id, completed=int(is_completed))
        load_tasks()

    def delete_task(task_id):
        main_db.delete_task(task_id)
        load_tasks()

    def set_filter(filter_val):
        nonlocal filter_type
        filter_type = filter_val
        load_tasks()



    task_input = ft.TextField(label="Введите задачу", expand=True, max_length=100)
    add_button = ft.ElevatedButton("Добавить", on_click=add_task)

    filter_buttons = ft.Row([
        ft.ElevatedButton("Все", on_click=lambda e: set_filter("all")),
        ft.ElevatedButton("Завершённые", on_click=lambda e: set_filter("completed")),
        ft.ElevatedButton("Незавершённые", on_click=lambda e: set_filter("uncompleted"))
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

    page.add(ft.Column([
        ft.Row([task_input, add_button], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Row([filter_buttons, sort_button]),  
        task_list
    ]))

    load_tasks()

if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main, view=ft.WEB_BROWSER)