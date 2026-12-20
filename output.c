#include <stdio.h> 
#include <stdlib.h> 

double divide(double numerator, double denominator) {
    if (denominator == 0) {
        fprintf(stderr, "Error: division by zero\n");
        exit(1);
    }
    return numerator / denominator;
}

int main(void) {
    printf("%.15g\n", 1.5);
printf("%d\n", 2);
    return 0;
}