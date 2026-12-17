async def vile_laboratory(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card and not self.action_object.chosen_second_card:
        if planet_pos == self.action_object.misc_target_planet:
            if not primary_player.get_card_given_pos(planet_pos, unit_pos).check_for_a_trait(
                    "Vehicle", primary_player.etekh_trait):
                self.action_object.misc_target_unit = (planet_pos, unit_pos)
                self.action_object.chosen_second_card = True
                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Vehicle unit.")
