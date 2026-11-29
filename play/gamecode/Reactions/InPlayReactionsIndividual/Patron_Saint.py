async def patron_saint(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            if not reaction.chosen_first_card:
                if (primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army" and
                    primary_player.get_faction_given_pos(planet_pos, unit_pos) == "Astra Militarum") or \
                        primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Ecclesiarchy"):
                    before_damage = primary_player.get_damage_given_pos(planet_pos, unit_pos)
                    primary_player.remove_damage_from_pos(planet_pos, unit_pos, 1, healing=True)
                    after_damage = primary_player.get_damage_given_pos(planet_pos, unit_pos)
                    if after_damage < before_damage:
                        reaction.misc_counter = reaction.misc_counter - 1
                    if reaction.misc_counter < 1:
                        reaction.chosen_first_card = True
                        reaction.misc_counter = 3
                        await self.send_update_message("Now place 3 faith.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target Astra Militarum army units and Ecclesiarchy units.")
            else:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
                    reaction.misc_counter = reaction.misc_counter - 1
                    if reaction.misc_counter < 1:
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
