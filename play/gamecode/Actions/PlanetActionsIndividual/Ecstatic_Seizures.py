async def ecstatic_seizures(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        if primary_player.get_ability_given_pos(chosen_planet, i) != "Frenzied Bloodthirster":
            primary_player.discard_attachments_from_card(chosen_planet, i)
    for i in range(secondary_player.count_units_at_planet(chosen_planet)):
        if not secondary_player.get_immune_to_enemy_events(chosen_planet, i, power=True):
            secondary_player.discard_attachments_from_card(chosen_planet, i)
    primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
    primary_player.aiming_reticle_coords_hand = None
    primary_player.resolve_played_any_event()
    self.action_cleanup()
