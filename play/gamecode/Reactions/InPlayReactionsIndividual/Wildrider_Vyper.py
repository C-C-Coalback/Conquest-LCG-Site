async def wildrider_vyper(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if og_pla != planet_pos:
            if player_owning_card.get_card_given_pos(planet_pos, unit_pos).valid_target_ashen_banner:
                primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                primary_player.move_unit_to_planet(og_pla, og_pos, planet_pos)
                self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " cannot move to that planet.")
