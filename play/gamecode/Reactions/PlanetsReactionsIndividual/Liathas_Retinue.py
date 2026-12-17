async def liathas_retinue(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if chosen_planet != self.last_planet_checked_for_battle:
        card = self.preloaded_find_card("Liatha's Retinue")
        primary_player.add_card_to_planet(card, chosen_planet, already_exhausted=True)
        retinue_index = -1
        for i in range(len(primary_player.cards_removed_from_game)):
            if primary_player.cards_removed_from_game[i] == "Liatha's Retinue":
                if primary_player.cards_removed_from_game_hidden[i] == "N":
                    retinue_index = i
        if retinue_index != -1:
            del primary_player.cards_removed_from_game[retinue_index]
            del primary_player.cards_removed_from_game_hidden[retinue_index]
        self.delete_reaction()
