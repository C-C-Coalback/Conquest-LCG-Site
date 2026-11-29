async def empower(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        if primary_player.get_card_given_pos(chosen_planet, i).get_is_unit():
            if primary_player.check_if_faction_given_pos(chosen_planet, i, "Eldar", own_event=True):
                primary_player.get_card_given_pos(chosen_planet, i).increase_extra_attack_until_end_of_battle(1)
                primary_player.get_card_given_pos(chosen_planet, i).positive_hp_until_eob += 1
    primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
    primary_player.aiming_reticle_coords_hand = None
    primary_player.resolve_played_any_event()
    self.action_cleanup()
