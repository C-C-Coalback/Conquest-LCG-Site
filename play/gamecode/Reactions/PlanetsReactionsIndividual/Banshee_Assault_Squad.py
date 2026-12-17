async def banshee_assault_squad(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    primary_player.remove_card_name_from_hand("Banshee Assault Squad")
    card = self.preloaded_find_card("Banshee Assault Squad")
    primary_player.add_card_to_planet(card, chosen_planet)
    self.delete_reaction()
    if primary_player.search_hand_for_card("Banshee Assault Squad"):
        self.create_reaction("Banshee Assault Squad", primary_player.name_player,
                             (int(primary_player.number), -1, -1))
