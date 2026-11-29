async def sivarla_soulbinder(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        og_pla, og_pos = self.action_object.misc_target_unit
        siv_pla, siv_pos = self.action_object.position_of_actioned_card
        if og_pla != chosen_planet:
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.reset_aiming_reticle_in_play(siv_pla, siv_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            self.mask_jain_zar_check_actions(primary_player, secondary_player)
            self.action_cleanup()
