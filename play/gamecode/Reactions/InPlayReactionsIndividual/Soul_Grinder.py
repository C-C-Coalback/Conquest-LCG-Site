async def soul_grinder(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_number() == game_update_string[1]:
            planet_pos_sg = self.reactions_needing_resolving[0].get_planet_pos()
            if planet_pos == planet_pos_sg:
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " cannot sacrifice that unit.")
