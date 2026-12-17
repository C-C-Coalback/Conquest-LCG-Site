async def mycetic_spores(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if self.action_object.player_with_action == self.name_1:
            primary_player = self.p1
        else:
            primary_player = self.p2
        if game_update_string[1] == primary_player.get_number():
            if primary_player.get_card_given_pos(planet_pos, unit_pos).get_has_hive_mind():
                self.action_object.misc_target_unit = (planet_pos, unit_pos)
                self.action_object.chosen_first_card = True
                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Hive-Mind unit.")
