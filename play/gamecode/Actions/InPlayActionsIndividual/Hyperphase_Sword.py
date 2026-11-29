async def hyperphase_sword(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        origin_pla, origin_pos, origin_att = self.action_object.misc_target_attachment
        if origin_pla == planet_pos and origin_pos != unit_pos:
            if primary_player.move_attachment_card(origin_pla, origin_pos, origin_att,
                                                   planet_pos, unit_pos):
                primary_player.reset_aiming_reticle_in_play(origin_pla, origin_pos)
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Unit must be at the same planet.")
