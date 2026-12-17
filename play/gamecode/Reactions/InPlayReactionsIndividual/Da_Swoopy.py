async def da_swoopy(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if player_owning_card.check_if_faction_given_pos(planet_pos, unit_pos, "Orks"):
                if player_owning_card.check_for_trait_given_pos(planet_pos, unit_pos, "Warrior"):
                    player_owning_card.get_card_given_pos(planet_pos, unit_pos).flying_eocr = True
                    await self.send_update_message(primary_player.get_name_given_pos(planet_pos, unit_pos) +
                                                   " gained the Flying keyword until the end of the combat round.")
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target Warrior units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target orks units.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target army units.")
