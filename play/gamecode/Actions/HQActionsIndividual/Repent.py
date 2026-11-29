async def repent(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.get_cost_given_pos(planet_pos, unit_pos) >= self.action_object.misc_counter:
            if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                if not self.action_object.chosen_first_card:
                    self.action_object.misc_target_unit = (planet_pos, unit_pos)
                    self.action_object.chosen_first_card = True
                    self.action_object.player_with_action = secondary_player.name_player
                    self.action_object.misc_counter = secondary_player.get_highest_cost_units()
                    primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                else:
                    self.action_object.player_with_action = secondary_player.name_player
                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                    atk1 = primary_player.get_attack_given_pos(planet_pos, unit_pos)
                    other_pla, other_pos = self.action_object.misc_target_unit
                    atk2 = secondary_player.get_attack_given_pos(other_pla, other_pos)
                    secondary_player.exhaust_given_pos(other_pla, other_pos)
                    secondary_player.reset_aiming_reticle_in_play(other_pla, other_pos)
                    primary_player.assign_damage_to_pos(planet_pos, unit_pos, atk2, by_enemy_unit=False)
                    secondary_player.assign_damage_to_pos(other_pla, other_pos, atk1, by_enemy_unit=False)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Card is not a ready unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Cost of unit does not match requirements.")
