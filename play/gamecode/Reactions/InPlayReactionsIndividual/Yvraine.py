async def yvraine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if abs(og_pla - planet_pos) == 1:
            if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if not player_owning_card.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                    player_owning_card.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOG")
                    player_owning_card.increase_health_of_unit_at_pos(planet_pos, unit_pos, 1, expiration="EOG")
                    player_owning_card.get_card_given_pos(planet_pos, unit_pos).yvraine_active = True
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " cannot target Elite units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target army units.")
