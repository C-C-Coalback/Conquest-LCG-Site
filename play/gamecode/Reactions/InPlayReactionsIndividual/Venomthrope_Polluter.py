async def venomthrope_polluter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if primary_player.check_for_warlord(planet_pos):
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
                    dest_planet = self.reactions_needing_resolving[0].get_planet_pos()
                    primary_player.move_unit_to_planet(planet_pos, unit_pos, dest_planet)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " cannot target warlord units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "You do not have a warlord at that planet.")
