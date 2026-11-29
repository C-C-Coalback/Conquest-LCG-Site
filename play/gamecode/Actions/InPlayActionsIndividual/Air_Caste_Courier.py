async def air_caste_courier(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            origin_pla, origin_pos, origin_att = self.action_object.misc_target_attachment
            if origin_pla != planet_pos or origin_pos != unit_pos:
                if primary_player.move_attachment_card(origin_pla, origin_pos, origin_att,
                                                       planet_pos, unit_pos):
                    primary_player.reset_aiming_reticle_in_play(origin_pla, origin_pos)
                    self.mask_jain_zar_check_actions(primary_player, secondary_player)
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Units are not at the same planet.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "No Attachment Chosen",
                                          "You need to select an attachment to move first.")
