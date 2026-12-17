async def bond_of_brotherhood(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        if primary_player.check_if_faction_given_pos(chosen_planet, i, "Tau", own_event=True):
            primary_player.get_card_given_pos(chosen_planet, i).positive_hp_until_eop += 2
        if primary_player.check_if_faction_given_pos(chosen_planet, i, "Astra Militarum"):
            primary_player.get_card_given_pos(chosen_planet, i).extra_attack_until_end_of_phase += 2
    primary_player.resolve_played_any_event()
    self.action_cleanup()
