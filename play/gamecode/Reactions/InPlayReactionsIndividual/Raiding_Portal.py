async def raiding_portal(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if planet_pos == reaction.misc_target_planet:
                if game_update_string[1] == primary_player.get_number():
                    if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Kabalite"):
                        if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                            reaction.misc_target_unit = (planet_pos, unit_pos)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                            reaction.chosen_first_card = True
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                              current_reaction + " can only target army units.")
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " can only target Kabalite units.")
