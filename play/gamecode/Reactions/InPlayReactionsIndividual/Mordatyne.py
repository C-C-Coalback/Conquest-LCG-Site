async def mordatyne(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if planet_pos == og_pla:
                    if not primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                        if reaction.misc_target_unit != (-1, -1):
                            primary_player.reset_aiming_reticle_in_play(reaction.misc_target_unit[0], reaction.misc_target_unit[1])
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        reaction.chosen_first_card = True
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " cannot target Elite units.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target units at its planet.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target army units.")
