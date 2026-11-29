async def sacaellums_finest(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if self.get_green_icon(chosen_planet):
        primary_player.remove_card_name_from_hand("Sacaellum's Finest")
        card = self.preloaded_find_card("Sacaellum's Finest")
        primary_player.add_card_to_planet(card, chosen_planet)
        self.sacaellums_finest_active = True
        self.delete_reaction()
