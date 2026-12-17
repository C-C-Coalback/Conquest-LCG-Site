async def seers_exodus(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if planet_pos == self.action_object.misc_target_planet:
            primary_player.move_unit_at_planet_to_hq(planet_pos, unit_pos)
