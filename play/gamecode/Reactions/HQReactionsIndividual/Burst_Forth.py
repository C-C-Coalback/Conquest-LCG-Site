async def burst_forth(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    card_type = primary_player.get_card_type_given_pos(planet_pos, unit_pos)
    if card_type == "Warlord" or card_type == "Synapse":
        primary_player.move_unit_to_planet(planet_pos, unit_pos, reaction.misc_target_planet)
        self.delete_reaction()
