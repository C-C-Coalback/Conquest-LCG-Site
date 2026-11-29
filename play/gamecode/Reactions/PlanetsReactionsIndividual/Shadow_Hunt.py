async def shadow_hunt(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    card_name = primary_player.cards_removed_from_game[reaction.misc_counter]
    card = self.preloaded_find_card(card_name)
    primary_player.add_card_to_planet(card, chosen_planet)
    target_index = -1
    for i in range(len(primary_player.cards_removed_from_game)):
        if primary_player.cards_removed_from_game[i] == card_name:
            if primary_player.cards_removed_from_game_hidden[i] == "N":
                target_index = i
    if target_index != -1:
        del primary_player.cards_removed_from_game[target_index]
        del primary_player.cards_removed_from_game_hidden[target_index]
    await primary_player.dark_eldar_event_played()
    if primary_player.get_resources() > 0:
        if primary_player.search_hand_for_card("Shadow Hunt"):
            self.create_reaction("Shadow Hunt", primary_player.name_player, (int(primary_player.number), -1, -1))
    self.delete_reaction()
