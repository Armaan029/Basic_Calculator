#include <stdio.h>
#include <math.h>

void show_menu() {
    printf("\n=== Simple Calculator ===\n");
    printf("1. Addition\n");
    printf("2. Subtraction\n");
    printf("3. Multiplication\n");
    printf("4. Division\n");
    printf("5. Power (a^b)\n");
    printf("6. Square root\n");
    printf("7. Exit\n");
    printf("Enter your choice (1-7): ");
}

int main() {
    int choice;
    double a, b, result;

    while (1) {
        show_menu();
        if (scanf("%d", &choice) != 1) {
            printf("Invalid input. Exiting.\n");
            break;
        }

        if (choice == 7) {
            printf("Goodbye!\n");
            break;
        }

        switch (choice) {
            case 1:
                printf("Enter two numbers: ");
                scanf("%lf %lf", &a, &b);
                result = a + b;
                printf("Result: %.2lf\n", result);
                break;
            case 2:
                printf("Enter two numbers: ");
                scanf("%lf %lf", &a, &b);
                result = a - b;
                printf("Result: %.2lf\n", result);
                break;
            case 3:
                printf("Enter two numbers: ");
                scanf("%lf %lf", &a, &b);
                result = a * b;
                printf("Result: %.2lf\n", result);
                break;
            case 4:
                printf("Enter two numbers (a / b): ");
                scanf("%lf %lf", &a, &b);
                if (b == 0) {
                    printf("Error: Division by zero is not allowed.\n");
                } else {
                    result = a / b;
                    printf("Result: %.2lf\n", result);
                }
                break;
            case 5:
                printf("Enter base and exponent (a^b): ");
                scanf("%lf %lf", &a, &b);
                result = pow(a, b);
                printf("Result: %.2lf\n", result);
                break;
            case 6:
                printf("Enter a number: ");
                scanf("%lf", &a);
                if (a < 0) {
                    printf("Error: Negative number has no real square root.\n");
                } else {
                    result = sqrt(a);
                    printf("Result: %.2lf\n", result);
                }
                break;
            default:
                printf("Invalid choice. Please try again.\n");
        }
    }

    return 0;
}
