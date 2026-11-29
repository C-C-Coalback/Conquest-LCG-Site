async def masked_hunter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_number() == game_update_string[1]:
            dest = og_pla
            if abs(dest - planet_pos) == 1:
                if primary_player.get_name_given_pos(planet_pos, unit_pos) == "Khymera":
                    primary_player.move_unit_to_planet(planet_pos, unit_pos, dest)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target Khymeras at adjacent planets.")
