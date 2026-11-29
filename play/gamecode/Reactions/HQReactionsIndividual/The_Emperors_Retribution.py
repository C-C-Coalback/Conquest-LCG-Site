async def the_emperors_retribution(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if not reaction.chosen_first_card:
        if game_update_string[1] == primary_player.number:
            if primary_player.get_card_type_given_pos(-2, unit_pos) == "Army":
                if primary_player.check_if_faction_given_pos(-2, unit_pos, "Space Marines", own_event=True):
                    if not primary_player.check_for_trait_given_pos(-2, unit_pos, "Elite"):
                        reaction.chosen_first_card = True
                        reaction.misc_target_unit = (-2, unit_pos)
                        primary_player.set_aiming_reticle_in_play(-2, unit_pos)
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " cannot target Elite units.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target Space Marines units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target army units.")
