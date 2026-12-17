async def montka_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == secondary_player.get_number():
        if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            total_atk = 0
            for i in range(primary_player.count_units_at_planet(planet_pos)):
                if primary_player.check_for_trait_given_pos(planet_pos, i, "Soldier"):
                    primary_player.exhaust_given_pos(planet_pos, i)
                    total_atk += primary_player.get_card_given_pos(planet_pos, unit_pos).attack
            if not secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
                secondary_player.assign_damage_to_pos(planet_pos, unit_pos, total_atk, by_enemy_unit=False)
            primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
            primary_player.resolve_played_any_event()
            self.queue_special_damage_begins_sound()
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
