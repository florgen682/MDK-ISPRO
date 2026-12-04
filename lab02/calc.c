/* Домашнее задание занятия 1: сумма, разность и произведение двух чисел. */
#include <stdio.h>

int main() {
    double a, b;

    printf("Vvedite pervoe chislo: ");
    scanf("%lf", &a);
    printf("Vvedite vtoroe chislo: ");
    scanf("%lf", &b);

    printf("Summa: %g\n", a + b);
    printf("Raznost: %g\n", a - b);
    printf("Proizvedenie: %g\n", a * b);
    return 0;
}
