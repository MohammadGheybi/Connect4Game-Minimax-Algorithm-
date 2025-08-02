from connect4_game import Connect4Game
from ui import Connect4UI, AI, CPU, USER_PIECE
from time import time

def print_results(results, depth, pruning, start, end):
    pruning_status = "Enabled" if pruning else "Disabled"
    print(
        f'Depth: {depth} | Pruning: {pruning_status} -> User Wins: {results[1]:3}, CPU Wins: {results[-1]:2}, Ties: {results[0]:2}, Time: {end - start:.2f}s'
    )

def check_results():
    """Run automated testing with different depths and pruning settings"""
    print("\n=== Automated Testing Results ===")
    for pruning in [True, False]:  
        for d in range(1, 5):
            results = {-1: 0, 0: 0, 1: 0}
            start = time()
            for _ in range(10):  
                game = Connect4Game(ui=False, minimax_depth=d, prune=pruning, game_mode="ai_vs_cpu")  
                results[game.play()] += 1
            end = time()
            print_results(results, d, pruning, start, end)

def get_user_settings():
    """Get game settings from user"""
    print("\n=== Connect 4 Game Setup ===")
    
    # Game mode selection
    print("\nSelect game mode:")
    print("1. AI vs CPU (automated)")
    print("2. User vs AI")
    print("3. User vs CPU")
    
    while True:
        try:
            mode_choice = int(input("Enter your choice (1-3): "))
            if mode_choice in [1, 2, 3]:
                break
            else:
                print("Please enter a number between 1 and 3.")
        except ValueError:
            print("Please enter a valid number.")
    
    game_modes = {
        1: "ai_vs_cpu",
        2: "user_vs_ai", 
        3: "user_vs_cpu"
    }
    game_mode = game_modes[mode_choice]
    
    # Only ask for depth and pruning if AI is involved
    if game_mode in ["ai_vs_cpu", "user_vs_ai"]:
        # Depth selection
        print("\nSelect AI depth (1-6):")
        print("1: Very Easy (Fast)")
        print("2: Easy")
        print("3: Medium")
        print("4: Hard")
        print("5: Very Hard")
        print("6: Expert (Slow)")
        
        while True:
            try:
                depth = int(input("Enter depth (1-6): "))
                if 1 <= depth <= 6:
                    break
                else:
                    print("Please enter a number between 1 and 6.")
            except ValueError:
                print("Please enter a valid number.")
        
        # Pruning selection
        print("\nEnable Alpha-Beta Pruning?")
        print("1. Yes (Faster, recommended)")
        print("2. No (Slower, but same results)")
        
        while True:
            try:
                pruning_choice = int(input("Enter your choice (1-2): "))
                if pruning_choice in [1, 2]:
                    break
                else:
                    print("Please enter 1 or 2.")
            except ValueError:
                print("Please enter a valid number.")
        
        pruning = pruning_choice == 1
    else:
        # For user vs CPU, use default values since CPU doesn't use minimax
        depth = 1
        pruning = True
    
    return game_mode, depth, pruning

def play_interactive_game(game_mode, depth, pruning):
    """Play an interactive game with the specified settings"""
    if game_mode == "user_vs_cpu":
        print(f"\nStarting {game_mode} game")
        print("Click on a column to make your move!")
    else:
        print(f"\nStarting {game_mode} game with depth {depth} and pruning {'enabled' if pruning else 'disabled'}")
        print("Click on a column to make your move!")
    
    game = Connect4Game(ui=True, minimax_depth=depth, prune=pruning, game_mode=game_mode)
    winner = game.play()
    
    # Display result
    if winner == AI:
        print("\nAI wins!")
    elif winner == CPU:
        print("\nComputer wins!")
    elif winner == USER_PIECE:
        print("\nYou win!")
    else:
        print("\nIt's a draw!")
    
    game.ui.quit()

def run_automated_games():
    """Run automated AI vs CPU games for testing"""
    print("\n=== Running Automated Games ===")
    ui_results = {-1: 0, 0: 0, 1: 0}
    num_ui_games = 10 

    for i in range(num_ui_games):
        print(f"Game {i+1}/{num_ui_games}")
        game = Connect4Game(ui=True, minimax_depth=5, prune=True, game_mode="ai_vs_cpu")
        result = game.play()
        ui_results[result] += 1
        game.ui.quit()

    print("\nResults from UI games:")
    print(f"AI Wins: {ui_results[1]}, CPU Wins: {ui_results[-1]}, Ties: {ui_results[0]}")

def main():
    """Main function with menu system"""
    while True:
        print("\n" + "="*50)
        print("           CONNECT 4 GAME")
        print("="*50)
        print("1. Play Interactive Game")
        print("2. Run Automated Testing")
        print("3. Run Automated Games (with UI)")
        print("4. Exit")
        
        try:
            choice = int(input("\nEnter your choice (1-4): "))
            
            if choice == 1:
                game_mode, depth, pruning = get_user_settings()
                play_interactive_game(game_mode, depth, pruning)
                
            elif choice == 2:
                check_results()
                
            elif choice == 3:
                run_automated_games()
                
            elif choice == 4:
                print("Goodbye!")
                break
                
            else:
                print("Please enter a number between 1 and 4.")
                
        except ValueError:
            print("Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
