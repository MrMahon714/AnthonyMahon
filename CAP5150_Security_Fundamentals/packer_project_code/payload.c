#include <stdio.h>
int main(void) {
    printf("\n");
    printf("  _    _ _____ _____  ______ _   _\n");
    printf(" | |  | |_   _|  __ \\|  ____| \\ | |\n");
    printf(" | |__| | | | | |  | | |__  |  \\| |\n");
    printf(" |  __  | | | | |  | |  __| | . ` |\n");
    printf(" | |  | |_| |_| |__| | |____| |\\  |\n");
    printf(" |_|  |_|_____|_____/|______|_| \\_|\n");
    printf("\n[+] Payload executed successfully. Fibonacci check: ");
    long a = 0, b = 1;
    for (int i = 0; i < 10; i++) { long tmp = a + b; a = b; b = tmp; }
    printf("F(10) = %ld\n", a);
    return 0;
}
