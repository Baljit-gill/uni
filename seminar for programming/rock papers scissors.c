#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(){
    int player, computer;
    int rounds = 5;
    int playerScore = 0, computerScore = 0;

    srand(time(NULL)); // seed 

    printf("Rock Paper Scissors! (5 Rounds)\n");
    
    for (int i = 1; i <= rounds; i++) {
        printf("\n--- Round %d ---\n", i);
        printf("Choose:\n");
        printf("0 = Rock\n1 = Paper\n2 = Scissors\n");
        printf("Your choice: ");
        scanf("%d", &player);

        //generate computer move (0–2)
        computer = rand() % 3;
        printf("Computer chose: %d\n", computer);
        if (player == computer) {
            printf("It's a tie!\n");
        }
        else if ((player == 0 && computer == 2) ||
                 (player == 1 && computer == 0) ||
                 (player == 2 && computer == 1)) {
            printf("You win this round!\n");
            playerScore++;
        }
        else {
            printf("Computer wins this round!\n");
            computerScore++;
        }
        printf("Score: You %d - %d Computer\n", playerScore, computerScore);
    }
    // Final result
    printf("\n=== Final Result ===\n");
    if (playerScore > computerScore) {
        printf("You win the game!\n");
    } 
    else if (computerScore > playerScore) {
        printf("Computer wins the game!\n");
    } 
    else {
        printf("The game is a tie!\n");
    }
    return 0;
}
