async def undying_saint(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if self.round_number != chosen_planet or secondary_player.has_initiative:
        if "Undying Saint" in primary_player.discard:
            primary_player.add_card_to_planet(self.preloaded_find_card("Undying Saint"), chosen_planet)
            primary_player.discard.remove("Undying Saint")
        if "Undying Saint" in primary_player.discard:
            self.create_reaction("Undying Saint", primary_player.name_player, (int(primary_player.number), -1, -1))
        self.delete_reaction()
