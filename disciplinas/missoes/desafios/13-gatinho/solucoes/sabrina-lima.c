#include <stdio.h>

struct Measurements {
    double ladder;
    double branch;
};

int main() {
    struct Measurements m;

    scanf("%lf %lf", &m.branch, &m.ladder);

    if (m.ladder >= m.branch) {
        printf("Alcanca\n");
    
    } else {
        double missing = (m.branch - m.ladder);
        printf("Faltam: %.2f\n", missing);
    }

    return 0;
}