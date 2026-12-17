async def extermination(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        if not primary_player.check_if_faction_given_pos(chosen_planet, i, "Necrons", own_event=True) and \
                not primary_player.get_card_given_pos(chosen_planet, i).get_unique():
            primary_player.apply_negative_health_eop(chosen_planet, i, 3)
    for i in range(secondary_player.count_units_at_planet(chosen_planet)):
        if not secondary_player.check_if_faction_given_pos(chosen_planet, i, "Necrons") and \
                not secondary_player.get_unique_given_pos(chosen_planet, i) and \
                not secondary_player.get_immune_to_enemy_events(chosen_planet, i):
            secondary_player.apply_negative_health_eop(chosen_planet, i, 3)
    if not primary_player.harbinger_of_eternity_active:
        primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
        primary_player.aiming_reticle_coords_hand = None
    primary_player.has_passed = True
    primary_player.resolve_played_any_event()
    self.action_cleanup()
