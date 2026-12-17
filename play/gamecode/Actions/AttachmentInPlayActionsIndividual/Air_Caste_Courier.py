async def air_caste_courier(self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos):
    if game_update_string[2] == primary_player.get_number():
        if not self.action_object.chosen_first_card:
            if self.action_object.position_of_actioned_card[0] == planet_pos:
                self.action_object.chosen_first_card = True
                self.action_object.misc_target_attachment = (planet_pos, unit_pos, attachment_pos)
                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Attachment must be at the same planet.")
