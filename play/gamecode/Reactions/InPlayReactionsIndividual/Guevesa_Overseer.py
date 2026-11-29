async def guevesa_overseer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if abs(planet_pos - og_pla) == 1:
            if not reaction.chosen_first_card:
                if not player_owning_card.check_if_faction_given_pos(planet_pos, unit_pos, "Tau"):
                    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                        player_owning_card.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, "EOG")
                        reaction.chosen_first_card = True
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        await self.send_update_message(player_owning_card.get_name_given_pos(planet_pos, unit_pos) +
                                                       " received +1 ATK! Now choose the +1 HP target.")
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " can only target army units.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target non-Tau units.")
            else:
                if not player_owning_card.check_if_faction_given_pos(planet_pos, unit_pos, "Tau"):
                    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                        if reaction.misc_target_unit != (planet_pos, unit_pos):
                            player_owning_card.increase_health_of_unit_at_pos(planet_pos, unit_pos, 1, "EOG")
                            await self.send_update_message(
                                player_owning_card.get_name_given_pos(planet_pos, unit_pos) +
                                " received +1 HP!")
                            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                            self.delete_reaction()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                              current_reaction + " cannot target the same unit for both effects.")
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " can only target army units.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target non-Tau units.")
