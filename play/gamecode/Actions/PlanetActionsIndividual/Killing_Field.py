async def killing_field(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        primary_player.get_card_given_pos(chosen_planet, i).lost_ranged_eop = True
    for i in range(secondary_player.count_units_at_planet(chosen_planet)):
        secondary_player.get_card_given_pos(chosen_planet, i).lost_ranged_eop = True
    self.action_cleanup()
