async def lost_in_the_webway_harlequin(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Harlequin"):
                if not self.action_object.chosen_first_card:
                    self.action_object.misc_target_unit = (planet_pos, unit_pos)
                    primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    self.action_object.chosen_first_card = True
                else:
                    other_pla, other_pos = self.action_object.misc_target_unit
                    primary_player.reset_aiming_reticle_in_play(other_pla, other_pos)
                    primary_player.switch_locations_of_units(planet_pos, unit_pos, other_pla, other_pos)
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Card is not a Harlequin unit.")
