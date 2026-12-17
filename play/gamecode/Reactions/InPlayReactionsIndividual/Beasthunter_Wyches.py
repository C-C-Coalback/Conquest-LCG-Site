async def beasthunter_wyches(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if int(primary_player.get_number()) == int(og_num):
            if primary_player.get_ability_given_pos(planet_pos, unit_pos) == "Beasthunter Wyches":
                if primary_player.get_card_given_pos(planet_pos, unit_pos).get_reaction_available():
                    if primary_player.spend_resources(1):
                        primary_player.get_card_given_pos(planet_pos, unit_pos). \
                            set_reaction_available(False)
                        primary_player.summon_token_at_hq("Khymera", 1)
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "That unit already used its ability.")
