async def kaptin_bluddflagg(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if chosen_planet != self.determine_leftmost_planet():
            og_pla, og_pos = self.action_object.misc_target_unit
            siv_pla, siv_pos = self.action_object.position_of_actioned_card
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.reset_aiming_reticle_in_play(siv_pla, siv_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            last_element_index = primary_player.count_units_at_planet(chosen_planet) - 1
            if last_element_index != -1:
                primary_player.ready_given_pos(chosen_planet, last_element_index)
            self.mask_jain_zar_check_actions(primary_player, secondary_player)
            self.action_cleanup()
        else:
            await self.send_update_message("That is the leftmost planet!")
