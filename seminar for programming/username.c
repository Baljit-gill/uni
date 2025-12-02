#include <stdio.h>

int main()
{
    char username[50];

    printf("enter a name: ");
    scanf("%s", username);

    printf("Hello, %s!\n", username);
    return 0;
}