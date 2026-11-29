async def mechanical_enhancement(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        if primary_player.check_if_faction_given_pos(chosen_planet, i, "Necrons", own_event=True):
            primary_player.get_card_given_pos(chosen_planet, i).positive_hp_until_eop += 2
    if not primary_player.harbinger_of_eternity_active:
        primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
        primary_player.aiming_reticle_coords_hand = None
    primary_player.resolve_played_any_event()
    self.action_cleanup()
