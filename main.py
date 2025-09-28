import customtkinter
import customtkinter as ctk

class Widgets:
    _PAD_SIZE_X : int = 15
    _PAD_SIZE_Y : int = 12

    def add_label(self, window, text, row, column, columnspan=1):
        lable = customtkinter.CTkLabel(window, text=text, font=('Ubuntu', 24))
        lable.grid(row=row, column=column, padx=self._PAD_SIZE_X, pady=self._PAD_SIZE_Y, sticky="ew", columnspan=columnspan)

    def add_button(self, window, text, command, row, column, columnspan=1):
        button = customtkinter.CTkButton(window, text=text, font=('Ubuntu', 20), command=command)
        button.grid(row=row, column=column, padx=self._PAD_SIZE_X, pady=self._PAD_SIZE_Y, sticky="ew", columnspan=columnspan)

    def add_combobox(self, window, values, row, column, columnspan=1):
        combobox = customtkinter.CTkComboBox(window, values=values, font=('Ubuntu', 18))
        combobox.grid(row=row, column=column, padx=self._PAD_SIZE_X, pady=self._PAD_SIZE_Y, columnspan=columnspan)
        return combobox

    def add_entry(self, window, placeholder, row, column, columnspan=1):
        entry = customtkinter.CTkEntry(window, placeholder_text=placeholder, font=('Ubuntu', 18))
        entry.grid(row=row, column=column, padx=self._PAD_SIZE_X, pady=self._PAD_SIZE_Y, sticky="ew", columnspan=columnspan)
        return entry

    def add_frame(self,window, row, column, columnspan=1):
        frame = customtkinter.CTkFrame(window,400,200)
        frame.grid(row=row, column=column, padx=self._PAD_SIZE_X, pady=self._PAD_SIZE_Y,sticky="ew",columnspan=columnspan)
        return frame

class AddFormulaLine(Widgets):
    def __init__(self, window, row):
        self.ingredient = self.add_entry(window, "Інгридієнт", row, 0)
        self.quantity = self.add_entry(window, "Кількість", row, 1)
        self.unit = self.add_combobox(window, ['кг', 'г', 'шт'], row, 2)

    def get_data(self):
        return self.ingredient, self.quantity, self.unit


class CreateRecipe(Widgets):
    def __init__(self):
        self.app = ctk.CTk()
        self.app.geometry("540x850")
        self.app.title("Створити рецепт")
        self.app.grid_rowconfigure(0, weight=0)
        self.app.grid_columnconfigure(1, weight=2)

        self.ingredients = []

        self.create_widgets()

    def create_widgets(self):
        self.add_label(self.app, "Назва рецепту", 0,0)
        self.recipe_name= self.add_entry(self.app, '', 0,1,)

        self.add_label(self.app, "Інгридієнти", 1,0,2)

        self.frame = self.add_frame(self.app,2,0,2)

        # self.frame.grid_columnconfigure(0, weight=3)
        # self.frame.grid_columnconfigure(1, weight=2)
        # self.frame.grid_columnconfigure(2, weight=0)

        for i in range(3):
            self.ingredients.append(AddFormulaLine(self.frame, i))

    def save_recipe(self):
        pass

    def run(self):
        self.app.mainloop()

if __name__ == '__main__':
    app = CreateRecipe()
    app.run()