from decimal import Decimal
from django import forms


class DeliveryForm(forms.Form):
    sender = forms.CharField(label="ФИО отправителя", max_length=120)
    phone = forms.CharField(label="Телефон", max_length=30,
                            widget=forms.TextInput(attrs={"type": "tel"}))
    origin = forms.CharField(label="Город отправки", max_length=80)
    destination = forms.CharField(label="Город получения", max_length=80)
    weight = forms.DecimalField(label="Вес (кг)", min_value=Decimal("0.1"),
                                max_value=100, widget=forms.NumberInput(attrs={"step": "any"}))
    service = forms.ChoiceField(label="Тип доставки", choices=[
        ("standard", "Стандартная"), ("express", "Экспресс"), ("same_day", "В тот же день")])
    promo_code = forms.CharField(label="Промокод", required=False,
                                 help_text="Код STUDENT даёт скидку 10%.")
    agree = forms.BooleanField(label="Согласен с условиями доставки")

    def clean_promo_code(self):
        code = self.cleaned_data["promo_code"].upper()
        if code and code != "STUDENT":
            raise forms.ValidationError("Неизвестный промокод.")
        return code

    def clean(self):
        data = super().clean()
        origin = data.get("origin", "")
        destination = data.get("destination", "")
        if origin and origin.casefold() == destination.casefold():
            self.add_error("destination", "Выберите другой город получения.")
        weight = data.get("weight")
        if data.get("service") == "express" and weight is not None and weight > 20:
            self.add_error("weight", "Для экспресс-доставки допустимо до 20 кг.")
        return data
