def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return round(bmi, 2)


def bmi_category(bmi):

    if bmi < 18.5:
        return "Underweight", "blue"

    elif bmi < 25:
        return "Normal", "green"

    elif bmi < 30:
        return "Overweight", "orange"

    else:
        return "Obese", "red"